-- Wererat mages component (22), the real area: Lothar's dungeon (AR0508) holds three Wererat Mages and seven Wererats, all at peace
-- until the dungeon's own script sets them off. The save must not have been in AR0508 (000000990 has).
-- In a copy of the game with the component:
--   python -I research/tools/mapgen/sbrun.py 000000202 research/tools/ingame/lothar.lua --env PSTF_TEST_TICK=1 --until "lothar: ok|TEST FAIL"
local n, mark = 0, nil
function pstfTestTick()
  n = n + 1
  if n == 2 then PSTF_EvalAs(PSTF_PartyId(0), 'TeleportParty("AR0508",[1500.2600],0)', 1) end
  if n < 5 then return end
  if PSTF_AreaRes() ~= 'AR0508' then if n > 400 then PSTF_Note('TEST FAIL: lothar: never reached AR0508') pstfTestTick = nil end return end
  mark = mark or n
  if n < mark + 40 then return end
  local c = {}
  for ref in string.gmatch(PSTF_ActorRefs(), '%-?%d+,(%-?%d+);') do
    local name = Infinity_FetchString(tonumber(ref)) or '?'
    c[name] = (c[name] or 0) + 1
  end
  local m, w = c['Wererat Mage'] or 0, c['Wererat'] or 0
  PSTF_Note((m == 3 and w == 7 and 'lothar: ok: ' or 'TEST FAIL: lothar: ') .. m .. ' mages, ' .. w .. ' wererats')
  pstfTestTick = nil
end
