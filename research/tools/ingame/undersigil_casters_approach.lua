-- The Undersigil casters on their own scripts, 330 px from the party: do they stay back and cast, or run up before
-- their first spell? They are fixed-point creatures, not ambushers, so they do not use the ambush XQ_HOLD.
-- From D:\pst-ee-forever, real time (party held):
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\undersigil_casters_approach.lua -Timeout 150
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'undersigil_casters_approach: ok|TEST FAIL'
-- Fails when one casts nothing, or walks or attacks before its first spell.
local LIST = {'XQUBM1', 'XQUBM2', 'XQUCL1', 'XQUCL2', 'XQLIZS'}
local END, HP = 700, 3000
local OFFSET = {{330, 0}, {286, 165}, {165, 286}, {-286, -165}, {-85, -319}}  -- walkable, about 330 px from the party
local n, tno, X, Y, before, C, tb = 0, nil, 0, 0, {}, {}, false
local function note(s) PSTF_Note('undersigil_casters_approach: ' .. s) end
local function ids()
  local t = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end
  return t
end
local function party(f) for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then f(q) end end end
local function pos(i) return X + OFFSET[i][1], Y + OFFSET[i][2] end
-- Attack (3) is none of the casters' own: turn-based, it is an attack of opportunity on someone walking past
local function runs(a) return a == 134 or a == 22 or a == 3 and not tb end
function pstfTestTick()
  n = n + 1
  if n == 2 then
    tno = PSTF_PartyId(0)
    X, Y = PSTF_SpritePos(tno, 1)
    tb = string.match(tostring(PSTF_CombatMode()), '^%d') == '1'
  end
  if n < 5 then return end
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
      local px, py = pos(i)
      PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', LIST[i], px, py), 1)
    elseif r == 3 then
      for k in pairs(ids()) do
        if not before[k] then
          local x, y = pos(i)
          PSTF_SetHp(k, HP, HP)
          C[i] = {id = k, name = LIST[i], c0 = PSTF_Casts(k), x = x, y = y, acts = '', early = 0, hit = 0, last = -1, far = 0}
        end
      end
      if not C[i] then PSTF_Note('TEST FAIL: undersigil_casters_approach: no ' .. LIST[i]) pstfTestTick = nil return end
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
      if c.early > 0 or c.far > 80 then bad = bad .. ' ' .. c.name .. ' ran up first' end
    end
    PSTF_Note(bad == '' and 'undersigil_casters_approach: ok' or 'TEST FAIL: undersigil_casters_approach:' .. bad)
    pstfTestTick = nil
  end
end
