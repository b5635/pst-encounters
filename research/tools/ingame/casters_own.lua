-- All encounter casters on their own scripts, all at once: how many spells they start and how many go off.
-- Real time (party held), from D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\casters_own.lua -Timeout 200
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'casters_own: ok|TEST FAIL'
-- Turn-based (three of them): the same with PSTF_TBC_AUTOPARTY='1' in place of PSTF_TBC_NOFIGHT.
-- Other casters in turn-based mode: change the three in LIST below.
-- Fails when a caster casts nothing or more than it has memorised, or when a spell goes off with no casting time.
-- modgen.py CASTERS: all memorised spells of each
local MAX = {XQHEDG = 6, XQHEDG2 = 11, XQXMAG = 8, XQTIFH = 6, XQWRCL = 7, XQRATL = 5, XQRATH = 9, XQNECR = 9, XQSKPR = 6, XQBHMG = 9, XQBHCL = 8, XQMKM = 8, XQMKC = 7, XQTPRI = 4, XQTMAG = 4, XQSDMAG = 7,
             XQUBM1 = 13, XQUBM2 = 13, XQUCL1 = 6, XQUCL2 = 6, XQLIZS = 6, XQBPIT = 5}
local ALL_NINE = false  -- true for the real-time run: all of them (else three when Forever's turn-based switch is on)
local LIST = {'XQHEDG', 'XQHEDG2', 'XQXMAG', 'XQTIFH', 'XQWRCL', 'XQNECR', 'XQSKPR', 'XQBHMG', 'XQBHCL', 'XQMKM', 'XQMKC', 'XQRATL', 'XQRATH', 'XQSDMAG',
              'XQUBM1', 'XQUBM2', 'XQUCL1', 'XQUCL2', 'XQLIZS'}  -- XQTPRI, XQTMAG: see mausoleum.lua; XQBPIT: baator_pitfiend.lua (in this crowd he often sees nobody)
local END = 1300
local n, tno, X, Y, before, C, mode = 0, nil, 0, 0, {}, {}, 0
local function note(s) PSTF_Note('casters_own: ' .. s) end
local function ids()
  local t = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end
  return t
end
function pstfTestTick()
  n = n + 1
  if n == 2 then  -- in a running fight nobody could be spawned: fights wait until all nine stand there
    tno = PSTF_PartyId(0)
    X, Y = PSTF_SpritePos(tno, 1)
    mode = tonumber(string.match(tostring(PSTF_CombatMode()), '^%d')) or 0
    if mode == 1 and not ALL_NINE then
      PSTF_CombatMode(0)
      LIST, END = {'XQNECR', 'XQSKPR', 'XQBHCL'}, 2600  -- three, so that each gets several turns
    end
  end
  if n == 5 + 4 * #LIST and #LIST == 3 then PSTF_CombatMode(1) end
  if n < 5 then return end
  if n % 5 == 0 then
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 then
        local _, _, h = PSTF_SpritePos(q, 1)
        if h and h < 500 then PSTF_SetHp(q, 900, 900) end
        if n % 600 == 5 and PSTF_TbcCurrent() == -1 then PSTF_StatusFxApply(q, 109, 0, 2, 60) end
      end
    end
  end
  local i, r = math.floor((n - 5) / 4) + 1, (n - 5) % 4
  if i <= #LIST then
    if r == 0 then
      before = ids()
      PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', LIST[i], math.floor(X - 330 + 15 * i), math.floor(Y - 30 + 25 * i)), 1)
    elseif r == 3 then
      local id
      for k in pairs(ids()) do if not before[k] then id = k end end
      if not id then PSTF_Note('TEST FAIL: casters_own: no ' .. LIST[i]) pstfTestTick = nil return end
      PSTF_SetHp(id, 3000, 3000)
      C[i] = {id = id, name = LIST[i], casts = PSTF_Casts(id), done = 0, cut = 0, instant = 0, t = 0, hp = 3000}
    end
  end
  for _, c in ipairs(C) do
    local a, k = PSTF_Action(c.id, 1), PSTF_Casts(c.id)
    local _, _, h = PSTF_SpritePos(c.id, 1)
    local casting = a == 31
    if casting then c.t = c.t + 1 end
    if k > c.casts then
      c.done = c.done + k - c.casts
      if c.t < 6 then c.instant = c.instant + 1 end
      c.casts, c.t = k, 0
    elseif not casting and c.t > 0 then
      c.cut = c.cut + 1
      note(string.format('%s cut after %d ticks: now action %d, state %X, HP %+d', c.name, c.t, a, PSTF_State(c.id, 1), h - c.hp))
      c.t = 0
    end
    c.hp = h
  end
  if n > END then
    local done, cut, bad = 0, 0, ''
    for _, c in ipairs(C) do
      note(string.format('%s: %d went off, %d cut, %d instant', c.name, c.done, c.cut, c.instant))
      done, cut = done + c.done, cut + c.cut
      if c.done > MAX[c.name] then bad = bad .. ' ' .. c.name .. ' over its spells' end
      if c.done == 0 then bad = bad .. ' ' .. c.name .. ' cast nothing' end
      if c.instant > 0 then bad = bad .. ' ' .. c.name .. ' instant' end
    end
    PSTF_Note((bad == '' and 'casters_own: ok: ' or 'TEST FAIL: casters_own:' .. bad .. ': ') .. done .. ' went off, ' .. cut .. ' cut')
    pstfTestTick = nil
  end
end
