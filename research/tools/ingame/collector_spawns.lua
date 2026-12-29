-- Collector mages component (14): the generic Collectors that respawn in AR0100, AR0101, AR0300 and AR0400 are all
-- level 2 mages now. Visits each area ROUNDS times, sets its respawn variable, counts Collectors by class, then removes
-- them so that the next visit rolls again. The first round only clears out whoever the save already has there.
-- Run through sbrun.py in a copy of the game with only this component (the ambush component would ambush the teleports),
-- any save, --env PSTF_TEST_TICK=1, --until 'collector_spawns: ok|TEST FAIL'
local AREAS = {
  {'AR0100', 750, 1022, '0100_Respawn', 4},
  {'AR0101', 2049, 599, 'Respawn_0101', 12},
  {'AR0300', 110, 1440, 'Respawn_0300', 2},
  {'AR0400', 2007, 1013, 'Respawn_0400', 4},
}
local ROUNDS = 2
local k, first, last, tick = 0, 0, 0, 0
local wait, tno, bad = 0, nil, ''
local pending, leaveAt = false, 0
local total = 0
local function note(s) PSTF_Note('collector_spawns: ' .. s) end
local function go()
  local a = AREAS[k % #AREAS + 1]
  PSTF_EvalAs(tno, 'SetGlobal("' .. a[4] .. '","GLOBAL",1)', 1)
  PSTF_EvalAs(tno, 'SetGlobal("AR0109_Visited","GLOBAL",1)', 1)
  PSTF_EvalAs(tno, string.format('TeleportParty("%s",[%d.%d],0)', a[1], a[2], a[3]), 1)
  wait = 0
end
function pstfTestTick()
  tick = tick + 1
  if pending then
    if tick < leaveAt then return end
    pending = false
    return go()
  end
  if tick == 5 then
    tno = PSTF_PartyId(0)
    k = (PSTF_AreaRes() == 'AR0100') and 1 or 0
    first, last = k + #AREAS, k + #AREAS * ROUNDS
    go()
  end
  if tick < 6 then return end
  wait = wait + 1
  local a = AREAS[k % #AREAS + 1]
  if wait > 900 then
    note('stuck in ' .. PSTF_AreaRes())
    PSTF_Note('TEST FAIL: collector_spawns: no way to ' .. a[1])
    pstfTestTick = nil
    return
  end
  if PSTF_AreaRes() ~= a[1] then wait = math.max(wait, 1) return end
  if not a.at then a.at = wait return end
  if wait - a.at < 150 then return end
  a.at = nil
  local c, other = 0, 0
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    local s = Infinity_FetchString(tonumber(ref))
    if s == 'Collector' then
      local cls = PSTF_Class(tonumber(id))
      if cls == 1 then c = c + 1 else other = other + 1 end
      PSTF_EvalAs(tonumber(id), 'DestroySelf()', 1)
    end
  end
  if k >= first then
    note(string.format('%s: %d mage collectors, %d other collectors', a[1], c, other))
    total = total + c
    if other ~= 0 then
      bad = bad .. ' ' .. a[1] .. ': ' .. c .. ' mages and ' .. other .. ' plain collectors;'
    end
  end
  k = k + 1
  if k < last then  -- let DestroySelf run before the area changes
    pending, leaveAt = true, tick + 10
    return
  end
  if total == 0 then bad = bad .. ' no Collector appeared in ' .. (ROUNDS - 1) .. ' counted rounds;' end
  PSTF_Note(bad == '' and ('collector_spawns: ok: ' .. total .. ' Collectors in ' .. (ROUNDS - 1) .. ' counted rounds, all mages')
    or 'TEST FAIL: collector_spawns:' .. bad)
  pstfTestTick = nil
end
