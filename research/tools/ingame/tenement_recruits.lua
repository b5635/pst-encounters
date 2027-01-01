-- Tenement of Thugs component (12): the mixed group in the bottom-right building's left room (the warehouse room has the
-- other four recruits, one mage and one Barking Thug; tenement.lua counts all of AR0403). The room now has four Starved
-- Dog Recruits and two Starved Dog Mages; the recruits fight the party with the game's 0403GANG script.
-- Real time, party held (PSTF_TBC_NOFIGHT): nothing about the party or the enemies is changed.
-- From D:\pst-ee-forever (save 000700032 has not visited AR0403):
--   tools\itest.ps1 -Save 000700032 -Lua D:\pst-encounters\research\tools\ingame\tenement_recruits.lua -Timeout 100
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'tenement_recruits: ok|TEST FAIL'
local SPOT = {3600, 2200}  -- walkable, among the group in the bottom-right building's left room
local RECRUIT, MAGE = 'Starved Dog Recruit', 'Starved Dog Mage'
local n, tno, bad = 0, nil, ''
local arrived, scanned, recs, mages, fought, moved = nil, nil, {}, 0, false, false
local function note(s) PSTF_Note('tenement_recruits: ' .. s) end
local function actors()
  local out = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    out[tonumber(id)] = {name = Infinity_FetchString(tonumber(ref))}
  end
  return out
end
local function finish(msg)
  note(msg)
  PSTF_Note(bad == '' and 'tenement_recruits: ok' or ('TEST FAIL: tenement_recruits:' .. bad))
  pstfTestTick = nil
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n == 5 then PSTF_EvalAs(tno, string.format('TeleportParty("AR0403",[%d.%d],0)', SPOT[1], SPOT[2]), 1) end
  if n < 6 then return end
  if not arrived then
    if PSTF_AreaRes() == 'AR0403' then arrived = n return end
    if n > 500 then finish('never reached AR0403') return end
    return
  end
  if not scanned and n == arrived + 25 then
    scanned = true
    for id, a in pairs(actors()) do
      local x, y = PSTF_SpritePos(id, 1)
      if x and (x - SPOT[1]) ^ 2 + (y - SPOT[2]) ^ 2 <= 450 * 450 then
        if a.name == RECRUIT then
          recs[#recs + 1] = {id = id, x = x, y = y}
        elseif a.name == MAGE then
          mages = mages + 1
        end
      end
    end
    if #recs ~= 4 then bad = bad .. ' ' .. #recs .. ' recruits in the room (wanted 4);' end
    if mages ~= 2 then bad = bad .. ' ' .. mages .. ' mages in the room (wanted 2);' end
    note(string.format('%d recruits and %d mages in the room', #recs, mages))
  end
  if scanned then
    for _, r in ipairs(recs) do
      local x, y = PSTF_SpritePos(r.id, 1)
      if x then
        if (x - r.x) ^ 2 + (y - r.y) ^ 2 > 30 * 30 then moved = true end
        local a = PSTF_Action(r.id, 1)
        if a == 3 or a == 134 then fought = true end
      end
    end
    if n > arrived + 500 then
      if not (fought or moved) then bad = bad .. ' no recruit attacked or moved;' end
      finish(string.format('fought=%s moved=%s', tostring(fought), tostring(moved)))
    end
  end
end
