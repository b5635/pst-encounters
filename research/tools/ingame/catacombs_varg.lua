-- Catacombs component (15): AR1400's Varg sections can spawn a Catacombs skeleton, mage, priest or Large Shadow.
-- Sets the Varg group's respawn variable, enters AR1400, looks for one of the new creatures; if all three spots
-- rolled Varg, destroys the Vargs and tries again (the fixed list is 12 Varg and 5 new creatures, so a round has a
-- good chance of one of ours; eight rounds make a miss very unlikely).
-- Real time, party held (PSTF_TBC_NOFIGHT): nothing about the party or the enemies is changed.
-- From D:\pst-ee-forever (a save that has not loaded AR1400 since component 15 was installed, or any save):
--   tools\itest.ps1 -Save 000700032 -Lua D:\pst-encounters\research\tools\ingame\catacombs_varg.lua -Timeout 240
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'catacombs_varg: ok|TEST FAIL'
local NEW = {['Large Shadow'] = true, ['Skeleton'] = true, ['Skeleton Warrior'] = true,
             ['Skeleton Guardian'] = true, ['Skeleton Priest'] = true, ['Skeleton Mage'] = true,
             ['Skeleton Fiend'] = true}
local SPOT, HONEY, ROUNDS = {469, 1011}, {750, 1022}, 8
local n, tno, bad, round = 0, nil, '', 0
local state, arrived, scanned, at, found = 'start', nil, nil, 0, {}
local function note(s) PSTF_Note('catacombs_varg: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function actors()
  local out = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    out[tonumber(id)] = Infinity_FetchString(tonumber(ref))
  end
  return out
end
local function round_start()
  round = round + 1
  state, arrived, scanned, at = 'leave', nil, nil, n
  found = {}
  PSTF_EvalAs(tno, 'SetGlobal("1400_Area_E","GLOBAL",1)', 1)
  PSTF_EvalAs(tno, string.format('TeleportParty("AR0100",[%d.%d],0)', HONEY[1], HONEY[2]), 1)
end
local function finish(msg)
  note(msg)
  PSTF_Note((bad == '' and 'catacombs_varg: ok' or ('TEST FAIL: catacombs_varg:' .. bad)) .. (msg and (' (' .. msg .. ')') or ''))
  pstfTestTick = nil
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 5 then return end
  if n == 5 then round_start() return end
  if n % 5 == 0 then
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 then
        local _, _, h = PSTF_SpritePos(q, 1)
        if h and h < 500 then PSTF_SetHp(q, 900, 900) end
      end
    end
  end
  if state == 'leave' then
    if PSTF_AreaRes() == 'AR0100' then
      state, arrived, at = 'home', n, n
      PSTF_EvalAs(tno, string.format('TeleportParty("AR1400",[%d.%d],0)', SPOT[1], SPOT[2]), 1)
    elseif n - at > 300 then finish('never reached AR0100') end
    return
  end
  if state == 'home' then
    if PSTF_AreaRes() == 'AR1400' then
      state, arrived = 'scan', n
    elseif n - at > 300 then finish('never reached AR1400') end
    return
  end
  if state == 'scan' and n >= arrived + 90 then
    local as, hit, vargs, total = actors(), nil, 0, 0
    for id, name in pairs(as) do
      if NEW[name] then
        hit = hit or name
        found[#found + 1] = name
        note(string.format('round %d: %s (%X)', round, name, id))
      elseif name == 'Lesser Vargouille' then
        vargs = vargs + 1
        PSTF_EvalAs(id, 'DestroySelf()', 1)
      end
      total = total + 1
    end
    if hit then
      finish(string.format('round %d had %s; %d Varg also there', round, hit, vargs))
      return
    end
    note(string.format('round %d: %d Varg, no new creature; trying again', round, vargs))
    if round >= ROUNDS then finish('no Catacombs creature after ' .. ROUNDS .. ' rounds') return end
    state, at = 'wait', n
    return
  end
  if state == 'wait' and n >= at + 30 then round_start() end
end
