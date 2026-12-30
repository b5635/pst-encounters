-- Wererat shamans component (21): some of the generic wererats of the Warrens of Thought (AR1600) really are shamans. The other
-- test, wererats.lua, makes its own shaman, so it missed that the spawn lists named a file that did not exist (2026-12-30).
-- 22 spots at one in four: all 22 without a shaman happens once in 560 runs.
-- The save must not have been in AR1600: in 000000126 the old wererats are still standing there and no new ones come.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000045 -Lua D:\pst-encounters\research\tools\ingame\wererat_spawns.lua -Timeout 100
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'wererat_spawns: ok|TEST FAIL'
local n, mark = 0, nil
function pstfTestTick()
  n = n + 1
  if n == 2 then PSTF_EvalAs(PSTF_PartyId(0), 'TeleportParty("AR1600",[2600.3300],0)', 1) end
  if n < 5 then return end
  if PSTF_AreaRes() ~= 'AR1600' then if n > 400 then PSTF_Note('TEST FAIL: wererat_spawns: never reached AR1600') pstfTestTick = nil end return end
  mark = mark or n
  if n < mark + 60 then return end
  local all = {}
  for ref in string.gmatch(PSTF_ActorRefs(), '%-?%d+,(%-?%d+);') do
    local name = Infinity_FetchString(tonumber(ref)) or '?'
    all[name] = (all[name] or 0) + 1
  end
  for k, v in pairs(all) do PSTF_Note('wererat_spawns: ' .. v .. ' ' .. k) end
  local s, w = all['Wererat Shaman'] or 0, all['Wererat'] or 0
  PSTF_Note((s > 0 and s + w >= 22) and 'wererat_spawns: ok' or 'TEST FAIL: wererat_spawns: ' .. s .. ' shamans, ' .. w .. ' wererats')
  pstfTestTick = nil
end
