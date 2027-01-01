-- Tenement of Thugs component (12): Sybil's script check, real time. The real Sybil in AR0403 is the XQSYBIL copy of the
-- game's SYBIL: level 7, 36 hp, ac 6, thac0 14, 400 xp, with a Bone Charm and a Blood Charm beside her Adder's Tear.
-- Her override uses the three items once each; the game's 0403HIVR still does the quest, the alarm and the fighting.
-- This is a script check, not a natural fight: the party is held, a copy of XQSYBIL is spawned away from the Starved
-- Dogs, made Enemy() and lowered to reach the Blood Charm, as alley.lua does with its copies. Do not judge difficulty by it.
-- From D:\pst-ee-forever (save 000700032 has not visited AR0403; Forever's own enemy-items feature off so these uses are
-- the script's, not the engine's):
--   tools\with_ini.ps1 -Set 'gameplay.enemy_items=0' -Run { tools\itest.ps1 -Save 000700032
--     -Lua D:\pst-encounters\research\tools\ingame\tenement_sybil.lua -Timeout 200
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'tenement_sybil: ok|TEST FAIL' }
local PARTY = {1350, 850}  -- quiet, about 900 px from the nearest Starved Dog, walkable
local SPAWN = {1350, 900}
local n, tno, bad = 0, nil, ''
local phase, arrived, scanAt = 0, nil, nil
local before, spawnAt, findAt
local copy, start, low, expected, prevHp
local actLast, useCount = {}, 0

local function note(s) PSTF_Note('tenement_sybil: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function finish(msg)
  note(msg)
  PSTF_Note((bad == '' and 'tenement_sybil: ok' or ('TEST FAIL: tenement_sybil:' .. bad)) .. (msg and (' (' .. msg .. ')') or ''))
  pstfTestTick = nil
end
local function fail(msg) bad = bad .. ' ' .. msg .. ';' finish(msg) end
local function ids()
  local t = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end
  return t
end
local function newId()
  local now = ids()
  for id in pairs(now) do if not before[id] then return id end end
end
local function watch(id)
  local a = PSTF_Action(id, 1)
  if a ~= actLast[id] then
    if a == 34 then useCount = useCount + 1 end
    actLast[id] = a
  end
end
local function resetWatch(id) actLast[id], useCount = nil, 0 end
local function kill(id) if id and id ~= -1 then PSTF_EvalAs(id, 'DestroySelf()', 1) end end
local function holdParty()
  for i = 0, 7 do
    local q = PSTF_PartyId(i)
    if q and q ~= -1 then
      PSTF_SetHp(q, 900, 900)
      if n % 20 == 0 then PSTF_StatusFxApply(q, 109, 0, 2, 60) end
    end
  end
end
local function spawn(cre)
  before = ids()
  PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', cre, SPAWN[1], SPAWN[2]), 1)
  findAt = n + 3
end

function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 5 then return end
  if n % 20 == 0 then holdParty() end

  if phase == 0 then
    PSTF_EvalAs(tno, string.format('TeleportParty("AR0403",[%d.%d],0)', PARTY[1], PARTY[2]), 1)
    phase, scanAt = 1, n + 600
    return
  end

  if phase == 1 then
    if not arrived then
      if PSTF_AreaRes() == 'AR0403' then arrived = n scanAt = n + 40 end
      if n > scanAt then fail('never reached AR0403') end
      return
    end
    if n < scanAt then return end
    spawn('XQSYBIL')
    phase = 2
    return
  end

  if phase == 2 then
    if n < findAt then return end
    local id = newId()
    if not id then
      if n > findAt + 100 then fail('no XQSYBIL copy spawned') end
      return
    end
    copy = id
    local th, ac, hp, maxhp = PSTF_Stats(copy)
    local lv = tonumber(PSTF_Stat(copy, 34))
    note(string.format('XQSYBIL copy: level %s, thac0 %s, ac %s, hp %s/%s', tostring(lv), tostring(th), tostring(ac), tostring(hp), tostring(maxhp)))
    check(lv == 7, 'Sybil is level ' .. tostring(lv) .. ', 7 wanted')
    check(th == 14 and ac == 6 and maxhp == 36, 'XQSYBIL is not thac0 14, ac 6, 36 hp')
    resetWatch(copy)
    PSTF_EvalAs(copy, 'Enemy()', 1)
    start = n
    phase = 3
    return
  end

  if phase == 3 then
    watch(copy)
    local _, ac, hp, maxhp = PSTF_Stats(copy)
    if useCount >= 2 and ac == 4 and PSTF_Action(copy, 1) ~= 34 then
      note(string.format('used Bone (ac %s) and Adder\'s Tear, %d item uses; hp %s/%s, effects [%s]',
        tostring(ac), useCount, tostring(hp), tostring(maxhp), tostring(PSTF_Effects(copy))))
      check(useCount == 2, 'used ' .. tostring(useCount) .. ' items before being hurt, 2 wanted')
      low = math.max(1, math.floor(maxhp * 0.2))
      expected = math.min(maxhp, low + 18)
      prevHp = low
      PSTF_SetHp(copy, low, maxhp)
      phase = 4
      return
    end
    if n > start + 900 then fail('Sybil did not use her Bone Charm and Adder\'s Tear') end
    return
  end

  if phase == 4 then
    watch(copy)
    local _, _, hp, maxhp = PSTF_Stats(copy)
    if hp >= expected then
      note(string.format('used Blood Charm: %s of %s hp', tostring(hp), tostring(maxhp)))
      check(hp == expected, 'the Blood Charm healed ' .. tostring(hp - prevHp) .. ', 18 wanted')
      check(useCount == 3, 'used ' .. tostring(useCount) .. ' items in all, 3 wanted')
      kill(copy)
      finish('level 7 Sybil and her three charms checked')
      return
    end
    if n > start + 1400 then fail('Sybil did not use her Blood Charm') end
  end
end
