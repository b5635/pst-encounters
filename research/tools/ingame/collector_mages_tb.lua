-- Collector mages component (14), turn-based: a Collector mage that has just turned hostile casts on its first turn,
-- rather than walking up and hitting somebody. Three variants stand 250 px from the party, neutral, and turn hostile
-- once the turn-based mode is on.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\collector_mages_tb.lua -Timeout 300
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_AUTOPARTY='1'} -Until 'collector_mages_tb: ok|TEST FAIL'
-- Fails when one attacks by hand (Attack 3, AttackReevaluate 134) in its own turn before its first spell, or never casts.
local WHO = {{'XQCMAG', -250, -60}, {'XQCMG2', -250, 0}, {'XQCMG3', -250, 60}}
local n, tno, X, Y, mode, before = 0, nil, 0, 0, 1, {}
local GO, END = 40, 3500
local function ids() local t = {} for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end return t end
local function finish(s) PSTF_CombatMode(mode, 'collector_mages_tb: put back') PSTF_Note(s) pstfTestTick = nil end
function pstfTestTick()
  n = n + 1
  if n == 2 then
    tno = PSTF_PartyId(0)
    X, Y = PSTF_SpritePos(tno, 1)
    mode = tonumber(string.match(tostring(PSTF_CombatMode()), '^%d')) or 1
    PSTF_CombatMode(0, 'collector_mages_tb')  -- nobody can be put into a running fight
    PSTF_EvalAs(tno, 'SetGlobal("AR0109_Visited","GLOBAL",1)', 1)
  end
  for i, w in ipairs(WHO) do
    if n == 4 + 4 * i then
      before = ids()
      PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', w[1], math.floor(X + w[2]), math.floor(Y + w[3])), 1)
    end
    if n == 7 + 4 * i then
      for k in pairs(ids()) do if not before[k] then w.id = k end end
      if not w.id then return finish('TEST FAIL: collector_mages_tb: no ' .. w[1]) end
      w.c0, w.acts, w.done, w.last = PSTF_Casts(w.id), '', 0, -1
      PSTF_SetHp(w.id, 3000, 3000)
    end
  end
  if n < GO then return end
  if n == GO then
    PSTF_CombatMode(1, 'collector_mages_tb')
    for _, w in ipairs(WHO) do PSTF_EvalAs(w.id, 'Enemy()', 1) end
  end
  if n % 5 == 0 then for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end end
  local cur, all = PSTF_TbcCurrent(), true
  for _, w in ipairs(WHO) do
    local a = PSTF_Action(w.id, 1)
    w.done = PSTF_Casts(w.id) - w.c0
    if cur == w.id and a ~= w.last then
      if w.done == 0 and (a == 3 or a == 134) and not w.early then w.early = n end
      if #w.acts < 200 then w.acts = w.acts .. ' ' .. n .. ':' .. a end
      w.last = a
    end
    all = all and (w.done > 0 or w.early)
  end
  if n > END or all then
    local bad = ''
    for _, w in ipairs(WHO) do
      PSTF_Note(string.format('collector_mages_tb: %s: %d casts, actions%s', w[1], w.done, w.acts))
      if w.early then bad = bad .. ' ' .. w[1] .. ' fought by hand first;'
      elseif w.done == 0 then bad = bad .. ' ' .. w[1] .. ' cast nothing;' end
    end
    finish(bad == '' and 'collector_mages_tb: ok' or 'TEST FAIL: collector_mages_tb:' .. bad)
  end
end
