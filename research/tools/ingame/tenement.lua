-- Tenement of Thugs component (12): the real AR0403, as the component leaves it, in a save that has not been there.
-- Two replaced Starved Dog Veterans and one Barking Thug are Starved Dog Mages at their old places; 11 recruits and 7
-- mages are in the area, with Sybil at level 7 (36 hp, ac 6, thac0 14). The mage beside the party casts its own
-- memorised spells (Spell + HaveSpell, never ForceSpell) in the fight that follows.
-- Real time, party held (PSTF_TBC_NOFIGHT): nothing about the party or the enemies is changed.
-- From D:\pst-ee-forever (save 000700032 has not visited AR0403):
--   tools\itest.ps1 -Save 000700032 -Lua D:\pst-encounters\research\tools\ingame\tenement.lua -Timeout 160
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'tenement: ok|TEST FAIL'
-- Inside tools\with_ini.ps1 -Set 'gameplay.enemy_items=0' -Run { ... }: with Forever's enemy items on, the mage gets a charm, and using it
-- counts here as a spell with no casting time.
local SPOT = {4350, 2020}  -- walkable, in the bottom-right building's room with the mage at 4289,1980
local MAGE, RECRUIT = 'Starved Dog Mage', 'Starved Dog Recruit'
local n, tno, bad = 0, nil, ''
local arrived, scanned, mage, c0, casts, t, instant = nil, nil, nil, nil, 0, 0, 0
local function note(s) PSTF_Note('tenement: ' .. s) end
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
  PSTF_Note((bad == '' and 'tenement: ok' or ('TEST FAIL: tenement:' .. bad)) .. (msg and (' (' .. msg .. ')') or ''))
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
    scanned = n
    local as, best, bd = actors(), nil, nil
    local nmages, nrecruits, nveterans, nbarks, sybil = 0, 0, 0, 0, nil
    for id, a in pairs(as) do
      if a.name == MAGE then
        nmages = nmages + 1
        local x, y = PSTF_SpritePos(id, 1)
        local d = (x - SPOT[1]) ^ 2 + (y - SPOT[2]) ^ 2
        if not bd or d < bd then best, bd = id, d end
      elseif a.name == RECRUIT then nrecruits = nrecruits + 1
      elseif a.name == 'Starved Dog Veteran' then nveterans = nveterans + 1
      elseif a.name == 'Sybil' then sybil = id
      elseif string.find(a.name, 'Starved Dog Barking', 1, true) then nbarks = nbarks + 1
      end
    end
    check(nmages == 7, tostring(nmages) .. ' Starved Dog Mages (wanted 7: the game has one, two veterans and a thug are mages, three more are in the rooms)')
    check(nrecruits == 11, tostring(nrecruits) .. ' Starved Dog Recruits (wanted 11: three thugs and two rooms of four)')
    check(nveterans == 5, tostring(nveterans) .. ' Starved Dog Veterans (wanted 5: the other 2 are now mages)')
    check(nbarks == 12, tostring(nbarks) .. ' Starved Dog Barking Thugs (wanted 12: 11 of the game\'s, one in the warehouse room)')
    if sybil then
      local th, ac, hp, maxhp = PSTF_Stats(sybil)
      local lv = tonumber(PSTF_Stat(sybil, 34))
      note(string.format('Sybil: level %s, thac0 %s, ac %s, hp %s/%s', tostring(lv), tostring(th), tostring(ac), tostring(hp), tostring(maxhp)))
      check(lv == 7, 'Sybil is level ' .. tostring(lv) .. ', 7 wanted')
      check(th == 14 and ac == 6 and maxhp == 36, 'Sybil is not thac0 14, ac 6, 36 hp')
    else
      check(false, 'Sybil is missing from AR0403')
    end
    note(string.format('AR0403: %d mages, %d recruits, %d veterans, %d barking thugs', nmages, nrecruits, nveterans, nbarks))
    if not best then finish('no mage near the party') return end
    mage, c0, casts, t = best, PSTF_Casts(best), 0, 0
    note(string.format('%d is %.0f px from the party\'s spot', mage, math.sqrt(bd)))
  end
  if scanned then
    local a, k = PSTF_Action(mage, 1), PSTF_Casts(mage)
    if a == 31 then t = t + 1 end
    if k > c0 then
      casts = casts + (k - c0)
      if t < 6 then instant = instant + 1 end
      note(string.format('spell %d started (action %d, %d casting ticks)', casts, a, t))
      c0, t = k, 0
    end
    if casts >= 2 or n > arrived + 700 then
      local why = string.format('mage %d: %d spells, %d instant', mage, casts, instant)
      check(casts >= 2, 'the mage cast only ' .. casts .. ' spells')
      check(instant == 0, 'a spell went off without casting time')
      check(casts <= 7, 'more spells than memorised: ' .. casts)
      finish(why)
    end
  end
end
