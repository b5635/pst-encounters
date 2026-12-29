-- Do the casters stay back and cast, or run up and fight by hand? All of them on their own scripts, 330 px from the party, held
-- by XQ_HOLD until all stand there, as in an ambush.
-- From D:\pst-ee-forever, real time (party held):
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\casters_approach.lua -Timeout 150
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'casters_approach: ok|TEST FAIL'
-- Turn-based (three hedge wizards): PSTF_TBC_AUTOPARTY='1' in place of PSTF_TBC_NOFIGHT, and a copy of this file with
-- PSTF_CombatMode(1) as its first line (the game starts in the mode it was left in); every turn is in combat.log.
-- Fails when one casts nothing, or walks or attacks before its first spell.
local LIST = {'XQHEDG', 'XQHEDG2', 'XQXMAG', 'XQTIFH', 'XQWRCL', 'XQNECR', 'XQSKPR', 'XQBHMG', 'XQBHCL', 'XQRATL', 'XQRATH', 'XQSDMAG',
              'XQUBM1', 'XQUBM2', 'XQUCL1', 'XQUCL2', 'XQLIZS'}  -- XQTPRI, XQTMAG: see mausoleum.lua
local END, HP, GO = 700, 3000, 68  -- GO: the attackers are let go
local n, tno, X, Y, before, C, tb = 0, nil, 0, 0, {}, {}, false
local function note(s) PSTF_Note('casters_approach: ' .. s) end
local function ids()
  local t = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end
  return t
end
local function party(f) for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then f(q) end end end
-- Attack (3) is none of the casters' own: turn-based, it is an attack of opportunity on someone walking past
local function runs(a) return a == 134 or a == 22 or a == 3 and not tb end
function pstfTestTick()
  n = n + 1
  if n == 2 then
    tno = PSTF_PartyId(0)
    X, Y = PSTF_SpritePos(tno, 1)
    tb = string.match(tostring(PSTF_CombatMode()), '^%d') == '1'
    if tb then PSTF_CombatMode(0) LIST, END = {'XQHEDG', 'XQHEDG', 'XQHEDG'}, 1500 end
  end
  if n < 5 then return end
  if n == 5 then PSTF_EvalAs(tno, 'SetGlobal("XQ_HOLD","GLOBAL",1)', 1) end
  if n == GO then
    if tb then PSTF_CombatMode(1) end
    PSTF_EvalAs(tno, 'SetGlobal("XQ_HOLD","GLOBAL",0)', 1)
  end
  if n % 5 == 0 then
    party(function(q)
      local _, _, h = PSTF_SpritePos(q, 1)
      if h and h < 500 then PSTF_SetHp(q, 900, 900) end
      if n % 600 == 5 and not tb then PSTF_StatusFxApply(q, 109, 0, 2, 60) end
    end)
  end
  local i, r = math.floor((n - 9) / 4) + 1, (n - 9) % 4
  if i >= 1 and i <= #LIST then
    if r == 0 then
      before = ids()
      PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', LIST[i], math.floor(X - 330 + 15 * i), math.floor(Y - 30 + 25 * i)), 1)
    elseif r == 3 then
      for k in pairs(ids()) do
        if not before[k] then
          local x, y = X - 330 + 15 * i, Y - 30 + 25 * i  -- where it was put, not where it has run to by now
          PSTF_SetHp(k, HP, HP)
          C[i] = {id = k, name = LIST[i], c0 = PSTF_Casts(k), x = x, y = y, acts = '', early = 0, hit = 0, last = -1, far = 0}
        end
      end
      if not C[i] then PSTF_Note('TEST FAIL: casters_approach: no ' .. LIST[i]) pstfTestTick = nil return end
    end
  end
  for _, c in ipairs(C) do
    local a, x, y = PSTF_Action(c.id, 1), PSTF_SpritePos(c.id, 1)
    local moved = math.sqrt((x - c.x) ^ 2 + (y - c.y) ^ 2)
    c.done = PSTF_Casts(c.id) - c.c0
    if c.done == 0 then
      if runs(a) then c.early = c.early + 1 end
      c.far = math.max(c.far, moved)
    end
    if runs(a) then c.hit = c.hit + 1 end
    if a ~= c.last and #c.acts < 170 then c.acts = c.acts .. ' ' .. n .. ':' .. a c.last = a end
    c.moved = moved
  end
  if n > END then
    local bad = ''
    for _, c in ipairs(C) do
      note(string.format('%s: %d casts; before the first: %d ticks walking up or attacking, %.0f px; all in all %d such ticks, %.0f px from its start; actions%s',
        c.name, c.done, c.early, c.far, c.hit, c.moved, c.acts))
      if c.done == 0 then bad = bad .. ' ' .. c.name .. ' cast nothing' end
      if c.early > 0 or c.far > 60 then bad = bad .. ' ' .. c.name .. ' ran up first' end
    end
    PSTF_Note(bad == '' and 'casters_approach: ok' or 'TEST FAIL: casters_approach:' .. bad)
    pstfTestTick = nil
  end
end
