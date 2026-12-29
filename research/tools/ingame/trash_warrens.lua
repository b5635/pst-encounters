-- Trash Warrens thugs component (16): the real AR0108, as the component leaves it, in a save that has not been there.
-- Six of the 23 thugs are now two Trash Warrens Mages, two Trash Warrens Priests and two bariaur Trash Warrens Brutes.
-- Real time; nothing about the party or the enemies is changed.
-- From D:\pst-ee-forever (a save that has never been in AR0108, e.g. 000700048 On To Ragpicker's Square):
--   tools\itest.ps1 -Save 000700048 -Lua D:\pst-encounters\research\tools\ingame\trash_warrens.lua -Timeout 160
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'trash_warrens: ok|TEST FAIL'
local SPOT = {701, 430}  -- walkable, at the entrance from AR0101
local n, tno, bad = 0, nil, ''
local arrived, scanned = nil, nil
local function note(s) PSTF_Note('trash_warrens: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function actors()
  local out = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    out[tonumber(id)] = {ref = tonumber(ref), name = Infinity_FetchString(tonumber(ref))}
  end
  return out
end
local function finish(msg)
  note(msg)
  PSTF_Note((bad == '' and 'trash_warrens: ok' or ('TEST FAIL: trash_warrens:' .. bad)) .. (msg and (' (' .. msg .. ')') or ''))
  pstfTestTick = nil
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n == 5 then PSTF_EvalAs(tno, string.format('TeleportParty("AR0108",[%d.%d],0)', SPOT[1], SPOT[2]), 1) end
  if n < 6 then return end
  if not arrived then
    if PSTF_AreaRes() == 'AR0108' then arrived = n return end
    if n > 500 then finish('never reached AR0108') return end
    return
  end
  if not scanned and n == arrived + 30 then
    scanned = n
    local nmage, npriest, nbrute, nthug = 0, 0, 0, 0
    for _, a in pairs(actors()) do
      if a.name == 'Trash Warrens Mage' then nmage = nmage + 1
      elseif a.name == 'Trash Warrens Priest' then npriest = npriest + 1
      elseif a.name == 'Trash Warrens Brute' then nbrute = nbrute + 1
      elseif a.name == 'Trash Warrens Thug' then nthug = nthug + 1
      end
    end
    note(string.format('AR0108: %d mages, %d priests, %d brutes, %d thugs', nmage, npriest, nbrute, nthug))
    check(nmage == 2, 'found ' .. nmage .. ' Trash Warrens Mages (wanted 2)')
    check(npriest == 2, 'found ' .. npriest .. ' Trash Warrens Priests (wanted 2)')
    check(nbrute == 2, 'found ' .. nbrute .. ' Trash Warrens Brutes (wanted 2)')
    check(nthug >= 17, 'found only ' .. nthug .. ' Trash Warrens Thugs (wanted at least 17)')
    finish('')
  end
end
