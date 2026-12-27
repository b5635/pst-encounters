-- Hive casters component (11): how many of the respawning Hive Thugs are casters? Visits the four Hive areas ROUNDS times, sets the
-- respawn variables, counts by name, then removes them so that the next visit rolls again. 35 thug sections a round.
-- Run through sbrun.py in a copy of the game with the component (any save), --env PSTF_TEST_TICK=1, --until 'hive_spawns: ok|TEST FAIL'
local AREAS = {{'AR0100', 1500, 1300, '0100_Respawn', 7}, {'AR0200', 1500, 1500, 'Respawn_0200', 7},
  {'AR0300', 1500, 1900, 'Respawn_0300', 10}, {'AR0400', 2072, 1879, 'Respawn_0400', 11}}
local ROUNDS = 7  -- the first only clears out whoever the save already has there
local k, first, last = 0, 0, 0
local wait, tno, n = 0, nil, {['Hive Thug'] = 0, ['Hive Priest'] = 0, ['Hive Wizard'] = 0}
local function note(s) PSTF_Note('hive_spawns: ' .. s) end
local function go()
  local a = AREAS[k % 4 + 1]
  PSTF_EvalAs(tno, 'SetGlobal("' .. a[4] .. '","GLOBAL",1)', 1)
  PSTF_EvalAs(tno, 'SetGlobal("AR0109_Visited","GLOBAL",1)', 1)
  PSTF_EvalAs(tno, string.format('TeleportParty("%s",[%d.%d],0)', a[1], a[2], a[3]), 1)
  wait = 0
end
local tick = 0
function pstfTestTick()
  tick = tick + 1
  if tick == 5 then tno = PSTF_PartyId(0) k = (PSTF_AreaRes() == 'AR0100') and 1 or 0 first, last = k + 4, k + 4 * ROUNDS go() end
  if tick < 6 then return end
  wait = wait + 1
  local a = AREAS[k % 4 + 1]
  if wait > 900 then note('stuck in ' .. PSTF_AreaRes()) PSTF_Note('TEST FAIL: hive_spawns: no way to ' .. a[1]) pstfTestTick = nil return end
  if PSTF_AreaRes() ~= a[1] then wait = math.max(wait, 1) return end
  if not a.at then a.at = wait return end
  if wait - a.at < 45 then return end
  a.at = nil
  local c = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    local s = Infinity_FetchString(tonumber(ref))
    if n[s] then n[s] = n[s] + (k >= first and 1 or 0) c[s] = (c[s] or 0) + 1 PSTF_EvalAs(tonumber(id), 'DestroySelf()', 1) end
  end
  note(string.format('%s: %d thugs, %d priests, %d wizards', a[1], c['Hive Thug'] or 0, c['Hive Priest'] or 0, c['Hive Wizard'] or 0))
  k = k + 1
  if k < last then return go() end
  local all, cast = n['Hive Thug'] + n['Hive Priest'] + n['Hive Wizard'], n['Hive Priest'] + n['Hive Wizard']
  note(string.format('all in all %d of %d are casters (%.0f %%): %d priests, %d wizards', cast, all, 100 * cast / math.max(all, 1), n['Hive Priest'], n['Hive Wizard']))
  PSTF_Note((n['Hive Priest'] > 0 and n['Hive Wizard'] > 0 and cast / all > 0.23 and cast / all < 0.43) and 'hive_spawns: ok' or 'TEST FAIL: hive_spawns')
  pstfTestTick = nil
end
