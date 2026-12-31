-- Dead Nations component (25), turn-based: Acaste's hit paralyses a party member, who loses exactly one of his own turns
-- (ACASTE_HOLD in modgen.py; owner, 2026-12-30: one round). A thug keeps the fight going once she is taken away, so that she cannot
-- hit him again. PST:EE Forever's own ghoul paralysis is off. Script check: hit points are reset. From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\acaste_tb.lua -Timeout 280
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_AUTOPARTY='1'} -Until 'acaste_tb: ok|TEST FAIL'
local n, tno, X, Y, aca, who, lost, mine, last = 0, nil, 0, 0, nil, nil, 0, false, -1
local function note(s) PSTF_Note('acaste_tb: ' .. s) end
local function stop(s) PSTF_Note(s) pstfTestTick = nil end
local function find(name)
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    if Infinity_FetchString(tonumber(ref)) == name then return tonumber(id) end
  end
end
local function party(f) for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then f(q) end end end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) PSTF_CombatMode(1) PSTF_GhoulTouch(0) end
  if n < 5 then return end
  if n % 3 == 0 then party(function(q) PSTF_SetHp(q, 900, 900) end) if aca and not who then PSTF_SetHp(aca, 3000, 3000) end end
  if n == 10 then PSTF_EvalAs(tno, string.format('CreateCreature("ACASTE",[%d.%d],0)', math.floor(X - 120), math.floor(Y - 20)), 1) end
  if n == 14 then PSTF_EvalAs(tno, string.format('CreateCreature("XQCOFF",[%d.%d],0)', math.floor(X - 330), math.floor(Y - 25)), 1) end
  if n == 20 then
    aca = find('Acaste')
    local thug = find('Curst Officer')
    if not aca or not thug then return stop('TEST FAIL: acaste_tb: Acaste or the other enemy did not appear') end
    PSTF_SetHp(thug, 3000, 3000)
    PSTF_EvalAs(aca, 'Enemy()', 1) PSTF_EvalAs(thug, 'Enemy()', 1)
  end
  if n < 20 then return end
  local cur = PSTF_TbcCurrent()
  if not who then
    party(function(q)
      local left = PSTF_HasEffect(q, 109, 1)
      if left > 0 and not who then who = q note(string.format('%X is paralysed at tick %d, %d ticks left', q, n, left)) end
    end)
    if who then PSTF_EvalAs(aca, 'DestroySelf()', 1) end
  elseif cur ~= last then
    if last == who and mine then
      if PSTF_HasEffect(who, 109, 1) > 0 then lost = lost + 1 note('a turn lost, ' .. PSTF_HasEffect(who, 109, 1) .. ' ticks left')
      else return stop((lost == 1 and 'acaste_tb: ok' or 'TEST FAIL: acaste_tb') .. ': ' .. lost .. ' turns lost, then he acted') end
    end
    mine = cur == who
    if mine then note('his turn starts, ' .. PSTF_HasEffect(who, 109, 1) .. ' ticks left') end
  end
  last = cur
  if n > 7000 then stop('TEST FAIL: acaste_tb: ' .. (who and 'his turns never came' or 'nobody was paralysed')) end
end
