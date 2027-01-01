-- Undersigil component (19): the marilith stands at her place in AR2000 once the party's average level is 9, comes at a party
-- she sees, and does not come a second time after she is gone. Script check: the party is held. (After a second scripted teleport
-- the whole game stands still in these tests, vanilla areas too, so the first one leads straight to her.)
-- From D:\pst-ee-forever, a party of level 9 or more, then one below it with PSTF_TBC_MAXHOLD unset (the test looks at the level itself):
--   tools\itest.ps1 -Save 000700182 -Lua D:\pst-encounters\research\tools\ingame\undersigil_marilith.lua -Timeout 150
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'undersigil_marilith: ok|TEST FAIL'
-- and the same with -Save 000700026: nobody may be there.
local n, tno, bad, visit, state, mark, high, her = 0, nil, '', 0, 'out', 0, nil, nil
local function note(s) PSTF_Note('undersigil_marilith: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function finish()
  PSTF_Note(bad == '' and 'undersigil_marilith: ok' or 'TEST FAIL: undersigil_marilith:' .. bad)
  pstfTestTick = nil
end
local function level()
  local sum, count = 0, 0
  for i = 0, 7 do
    local q = PSTF_PartyId(i)
    if q and q ~= -1 then
      local best = 0
      for v in string.gmatch(tostring(PSTF_Stat(q, 34, 68, 69)), '-?%d+') do best = math.max(best, tonumber(v) or 0) end
      sum, count = sum + best, count + 1
    end
  end
  return sum / math.max(count, 1)
end
local function all()
  local t = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    if Infinity_FetchString(tonumber(ref)) == 'Marilith' then t[#t + 1] = tonumber(id) end
  end
  return t
end
local function go(area, x, y) PSTF_EvalAs(tno, string.format('TeleportParty("%s",[%d.%d],0)', area, x, y), 1) end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 5 then return end
  if n == 5 then high = level() note(string.format('average level %.1f', high)) high = math.floor(high) > 8 state, mark, visit = 'in', n, 1 go('AR2000', 3420, 2960) return end
  if n > mark + 500 then check(false, 'stuck: ' .. state .. ' in ' .. tostring(PSTF_AreaRes())) return finish() end
  if state == 'out' and PSTF_AreaRes() == 'AR0600' and n > mark + 20 then
    state, mark, visit = 'in', n, visit + 1
    go('AR2000', 3420, 2960)
  elseif state == 'in' and PSTF_AreaRes() == 'AR2000' and n > mark + 60 then
    local m = all()
    note(string.format('visit %d: %d mariliths', visit, #m))
    check(#m == ((high and visit == 1) and 1 or 0), 'visit ' .. visit .. ': ' .. #m .. ' mariliths')
    if not high or visit == 2 or not m[1] then return finish() end
    local x, y = PSTF_SpritePos(m[1], 1)
    check(math.abs(x - 3700) < 400 and math.abs(y - 3150) < 350, 'not near her place')  -- she may be on her way already
    her, state, mark = m[1], 'meet', n
  elseif state == 'meet' then
    local a = PSTF_Action(her, 1)
    if (n - mark) % 60 == 0 then
      local x, y = PSTF_SpritePos(tno, 1)
      local hx, hy = PSTF_SpritePos(her, 1)
      note(string.format('party at %d,%d, she at %d,%d, action %d, side %s', x, y, hx, hy, a, tostring(PSTF_Side(her, 1))))
    end
    if a == 3 or a == 134 then
      note('she attacks after ' .. n - mark .. ' ticks')
      PSTF_EvalAs(her, 'DestroySelf()', 1)
      state, mark = 'out', n go('AR0600', 1500, 1500)
    elseif n > mark + 400 then check(false, 'she never attacked, action ' .. a) finish() end
  end
end
