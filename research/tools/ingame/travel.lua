-- Where may an ambush start? Only on a trip straight from one street area to another: not on leaving a building, nor on leaving the
-- Mortuary after the party was last in some other street (the owner's bug, 2026-12-27), nor between the Lower Ward (AR0500) and the
-- Clerk's Ward (AR0600), while the Clerk's Ward to the Hive still may (owner, 2026-12-30). Ward spots: guard1 and ucho2 in spawn_index.csv.
-- Needs the "guaranteed" component (4), or the last step fails.
-- From D:\pst-ee-forever (the save stands in AR0400):
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\travel.lua -Timeout 200
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'travel: ok|TEST FAIL'
local STEPS = {  -- area, spot, may an ambush start on arrival?
  {'AR0201', 1294, 2538}, {'AR0200', 2785, 1468, false}, {'AR0201', 1294, 2538}, {'AR0200', 2785, 1468, false},
  {'AR0201', 1294, 2538}, {'AR0500', 1593, 1070, false}, {'AR0600', 2365, 1967, false}, {'AR0500', 1593, 1070, false},
  {'AR0600', 2365, 1967, false}, {'AR0300', 1490, 1271, true}}
local n, i, t = 0, 0, 0
local function eval(s) PSTF_EvalAs(PSTF_PartyId(0), s, 1) end
local function finish(s) PSTF_Note(s) pstfTestTick = nil end
local function go()
  i, t = i + 1, 0
  local s = STEPS[i]
  if not s then return finish('travel: ok') end
  s.from = PSTF_AreaRes()
  eval(string.format('TeleportParty("%s",[%d.%d],0)', s[1], s[2], s[3]))
end
function pstfTestTick()
  n = n + 1
  -- one at a time, a call throws out the one before it; without these the visits below count as first ones, which are always safe
  if n == 10 then eval('SetGlobal("XQ_SEEN_AR0200","GLOBAL",1)') end
  if n == 30 then eval('SetGlobal("XQ_SEEN_AR0300","GLOBAL",1)') end
  if n == 50 then eval('SetGlobal("XQ_SEEN_AR0500","GLOBAL",1)') end
  if n == 70 then eval('SetGlobal("XQ_SEEN_AR0600","GLOBAL",1)') end
  if n < 90 then return end
  if i == 0 then return go() end
  t = t + 1
  local s, here = STEPS[i], PSTF_AreaRes()
  if string.sub(here, 1, 4) == 'AR95' then
    if not s[4] then return finish('TEST FAIL: travel: ambushed in ' .. here .. ' on the way from ' .. s.from .. ' to ' .. s[1]) end
    PSTF_Note('travel: ' .. s.from .. ' to ' .. s[1] .. ', ambushed as it should be')
    return go()
  end
  if here == s[1] and not s.at then s.at = t end
  if s.at and t - s.at > 90 and not s[4] then
    PSTF_Note('travel: ' .. s.from .. ' to ' .. s[1] .. ', no ambush')
    return go()
  end
  if t > 400 then finish('TEST FAIL: travel: in ' .. here .. ', wanted ' .. s[1] .. (s[4] and ' and an ambush' or '')) end
end
