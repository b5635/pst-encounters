-- The cranium rat pack: five rats and their caster 330 px from the party (held), on their own scripts.
-- From D:\pst-ee-forever, real time:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\rats.lua -Timeout 150
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'rats: ok|TEST FAIL'
-- Turn-based: put the line TURNS = true above this one (a copy), PSTF_TBC_AUTOPARTY='1' instead of NOFIGHT, -Timeout 480.
--   Forever has a waiting enemy attack on its turn, so only the caster is checked there: all its spells, then done.
-- 1. While the caster has spells the others stay where they are. Once it fights by hand they all rush in.
-- 2. A second pack whose caster is killed after 3 s: the others rush in then, not before.
local SPELLS, HP = 5, 3000  -- XQRATL's memorised spells
local n, t0, round, tno, X, Y, before, R, L = 0, 0, 1, nil, 0, 0, {}, {}, nil
local freed, killed, bad = nil, nil, ''
local function note(s) PSTF_Note('rats: ' .. s) end
local function ids()
  local t = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end
  return t
end
local function party(f) for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then f(q) end end end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) if TURNS then PSTF_CombatMode(0) end end  -- nobody can be put into a running fight
  if n < 5 then return end
  if n % 5 == 0 then
    party(function(q)
      local _, _, h = PSTF_SpritePos(q, 1)
      if h and h < 500 then PSTF_SetHp(q, 900, 900) end
      if n % 300 == 5 then PSTF_StatusFxApply(q, 109, 0, 2, 60) end
    end)
  end
  local k = n - t0
  if k == 5 then
    PSTF_EvalAs(tno, 'SetGlobal("XQ_HOLD","GLOBAL",1)', 1)
    PSTF_EvalAs(tno, 'SetGlobal("XQ_RATS","GLOBAL",1)', 1)
  end
  local i, r = math.floor((k - 9) / 4) + 1, (k - 9) % 4
  if i >= 1 and i <= 6 then
    if r == 0 then
      before = ids()
      PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', i == 1 and 'XQRATL' or 'XQRAT',
        math.floor(X - 330 + 15 * i), math.floor(Y - 30 + 25 * i)), 1)
    elseif r == 3 then
      local id
      for a in pairs(ids()) do if not before[a] then id = a end end
      if not id then PSTF_Note('TEST FAIL: rats: rat ' .. i .. ' did not appear') pstfTestTick = nil return end
      if i > 1 or round == 1 then PSTF_SetHp(id, HP, HP) end
      local x, y = PSTF_SpritePos(id, 1)
      local c = {id = id, x = x, y = y, c0 = PSTF_Casts(id), early = 0, rush = nil}
      if i == 1 then L = c else R[i - 1] = c end
    end
  end
  if k < 40 then return end
  if k == 40 then PSTF_EvalAs(tno, 'SetGlobal("XQ_HOLD","GLOBAL",0)', 1) if TURNS then PSTF_CombatMode(1) end end
  if round == 2 and k == 130 then PSTF_EvalAs(L.id, 'Kill(Myself)', 1) killed, freed = k, k end
  if not killed then
    L.done = PSTF_Casts(L.id) - L.c0
    if not freed and PSTF_Action(L.id, 1) == 134 then freed = k end
  end
  if TURNS then
    if L.done >= SPELLS then PSTF_Note('rats: ok') pstfTestTick = nil
    elseif k > 9000 then PSTF_Note('TEST FAIL: rats: turn-based: caster cast ' .. L.done) pstfTestTick = nil end
    return
  end
  for _, c in ipairs(R) do
    local x, y = PSTF_SpritePos(c.id, 1)
    local moved = math.sqrt((x - c.x) ^ 2 + (y - c.y) ^ 2)
    if not freed and moved > 30 then c.early = c.early + 1 end
    if freed and not c.rush and moved > 60 then c.rush = k - freed end
  end
  if (freed and k > freed + 120) or k > 1500 then
    local s = string.format('round %d: caster cast %d, %s at tick %s; rats', round, L.done or 0, killed and 'killed' or 'out of spells', tostring(freed))
    for j, c in ipairs(R) do
      s = s .. string.format(' %d early/rush after %s', c.early, tostring(c.rush))
      if c.early > 0 then bad = bad .. ' round ' .. round .. ' rat ' .. j .. ' early' end
      if not c.rush then bad = bad .. ' round ' .. round .. ' rat ' .. j .. ' never rushed' end
    end
    note(s)
    if round == 1 and (L.done or 0) < SPELLS - 1 then bad = bad .. ' too few spells' end
    for _, c in ipairs(R) do PSTF_EvalAs(c.id, 'DestroySelf()', 1) end
    if not killed then PSTF_EvalAs(L.id, 'DestroySelf()', 1) end
    if round == 2 then
      PSTF_Note(bad == '' and 'rats: ok' or 'TEST FAIL: rats:' .. bad)
      pstfTestTick = nil
    end
    round, t0, R, L, freed, killed = 2, n, {}, nil, nil, nil
  end
end
