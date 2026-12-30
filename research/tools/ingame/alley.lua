-- Alley of Dangerous Angles component (18), script check, real time. AR0301's leaders are the buffed XQKRYST and
-- XQRWILL (same bodies, dialogue, death variables and gang scripts), and their override scripts use their PST charms,
-- with Murk and Adder's Tear for William.
-- The gang spawn sections keep their general/default scripts and can be a level 2 mage one time in four; this checks
-- both mage creatures cast their two different first-level spells with the zone's own scripts. Party held so the checks do not
-- turn into a fight test (no hit points or stats changed for difficulty; copies are kept alive only for the check).
-- From D:\pst-ee-forever (a save that has not visited AR0301 since component 18 was installed). Forever's own
-- enemy-items feature is turned off so these checks see the script's uses, not the engine's automatic charm use:
--   tools\with_ini.ps1 -Set 'gameplay.enemy_items=0' -Run { tools\itest.ps1 -Save '000700012-01 Start'
--     -Lua D:\pst-encounters\research\tools\ingame\alley.lua -Timeout 260
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'alley: ok|TEST FAIL' }
local PARTY = {2650, 200}  -- far from both gangs, walkable
local SPAWN = {2800, 200}
local n, tno, bad = 0, nil, ''
local phase, arrived, scanAt = 0, nil, nil
local before, spawnAt, findAt
local kActor, wActor, kCopy, wCopy, m1, m2
local kStart, wStart, kLow, kBeforeHeal, wStep, wPrevHp
local actLast, useCount = {}, {}

local function note(s) PSTF_Note('alley: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function finish(msg)
  note(msg)
  PSTF_Note((bad == '' and 'alley: ok' or ('TEST FAIL: alley:' .. bad)) .. (msg and (' (' .. msg .. ')') or ''))
  pstfTestTick = nil
end
local function fail(msg) bad = bad .. ' ' .. msg .. ';' finish(msg) end
local function ids()
  local t = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end
  return t
end
local function actors()
  local out = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    out[tonumber(id)] = {ref = tonumber(ref), name = Infinity_FetchString(tonumber(ref))}
  end
  return out
end
local function newId()
  local now = ids()
  for id in pairs(now) do if not before[id] then return id end end
end
local function watch(id)
  local a = PSTF_Action(id, 1)
  if a ~= actLast[id] then
    if a == 34 then useCount[id] = (useCount[id] or 0) + 1 end
    actLast[id] = a
  end
end
local function resetWatch(id) actLast[id], useCount[id] = nil, 0 end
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
local function partyHasEffect(fragment)
  for i = 0, 7 do
    local q = PSTF_PartyId(i)
    if q and q ~= -1 and string.find(PSTF_Effects(q) or '', fragment, 1, true) then return true end
  end
  return false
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
    PSTF_EvalAs(tno, string.format('TeleportParty("AR0301",[%d.%d],0)', PARTY[1], PARTY[2]), 1)
    phase, scanAt = 1, n + 600
    return
  end

  if phase == 1 then
    if not arrived then
      if PSTF_AreaRes() == 'AR0301' then arrived = n scanAt = n + 40 end
      if n > scanAt then fail('never reached AR0301') end
      return
    end
    if n < scanAt then return end
    local as, c = actors(), {}
    for id, a in pairs(as) do
      c[a.name] = (c[a.name] or 0) + 1
      if a.name == 'Krystall' then kActor = kActor or id end
      if a.name == 'Rotten William' then wActor = wActor or id end
    end
    note(string.format('AR0301: %d Razor Angels, %d Razor Angel Mages, %d Darkalley Shivs, %d Darkalley Shiv Mages',
      c['Razor Angel'] or 0, c['Razor Angel Mage'] or 0, c['Darkalley Shiv'] or 0, c['Darkalley Shiv Mage'] or 0))
    check((c['Razor Angel'] or 0) + (c['Razor Angel Mage'] or 0) == 17, 'the Razor Angel spawn sections did not make 17')
    check((c['Darkalley Shiv'] or 0) + (c['Darkalley Shiv Mage'] or 0) == 16, 'the Darkalley Shiv spawn sections did not make 16')
    check(kActor ~= nil, 'Krystall is missing from AR0301')
    check(wActor ~= nil, 'Rotten William is missing from AR0301')
    if kActor then
      local th, ac, hp, maxhp = PSTF_Stats(kActor)
      note(string.format('Krystall: thac0 %s, ac %s, hp %s/%s',
        tostring(th), tostring(ac), tostring(hp), tostring(maxhp)))
      check(th == 15 and ac == 6 and maxhp >= 30, 'Krystall is not the buffed level 6 leader')
    end
    if wActor then
      local th, ac, hp, maxhp = PSTF_Stats(wActor)
      note(string.format('Rotten William: thac0 %s, ac %s, hp %s/%s',
        tostring(th), tostring(ac), tostring(hp), tostring(maxhp)))
      check(th == 15 and ac == 6 and maxhp >= 30, 'Rotten William is not the buffed level 6 leader')
    end
    spawn('XQKRYST')
    phase = 2
    return
  end

  if phase == 2 then
    if n < findAt then return end
    local id = newId()
    if not id then
      if n > findAt + 100 then fail('no XQKRYST copy spawned') end
      return
    end
    kCopy = id
    resetWatch(kCopy)
    local th, ac, hp, maxhp = PSTF_Stats(kCopy)
    note(string.format('Krystall copy: thac0 %s, ac %s, hp %s/%s',
      tostring(th), tostring(ac), tostring(hp), tostring(maxhp)))
    check(th == 15 and ac == 6 and maxhp >= 30, 'the XQKRYST copy is not the buffed leader')
    PSTF_EvalAs(kCopy, 'Enemy()', 1)
    kStart = n
    phase = 3
    return
  end

  if phase == 3 then
    watch(kCopy)
    local cnt = useCount[kCopy] or 0
    local th, ac, hp, maxhp = PSTF_Stats(kCopy)
    if not kLow and cnt >= 2 and ac == 4 and partyHasEffect('60:') then
      note(string.format('Krystall used her Bone Charm (AC %s) and Corpse Fly (party has 60:); hp %s/%s, effects [%s]',
        tostring(ac), tostring(hp), tostring(maxhp), tostring(PSTF_Effects(kCopy))))
      kLow = true
      kBeforeHeal = math.max(1, math.floor(maxhp * 0.2))
      kExpected = math.min(maxhp, kBeforeHeal + 18)
      PSTF_SetHp(kCopy, kBeforeHeal, maxhp)
      return
    end
    if kLow and hp >= kExpected then
      note(string.format('Krystall used her Blood Charm: %s of %s hp, effects [%s]',
        tostring(hp), tostring(maxhp), tostring(PSTF_Effects(kCopy))))
      check(hp == kExpected, 'the Blood Charm healed ' .. tostring(hp - kBeforeHeal) .. ', 18 wanted')
      kill(kCopy)
      phase, spawnAt = 4, n + 5
      return
    end
    if n > kStart + 800 then fail('Krystall did not use her items') end
    return
  end

  if phase == 4 then
    if n < spawnAt then return end
    spawn('XQRWILL')
    phase = 5
    return
  end

  if phase == 5 then
    if n < findAt then return end
    local id = newId()
    if not id then
      if n > findAt + 100 then fail('no XQRWILL copy spawned') end
      return
    end
    wCopy = id
    resetWatch(wCopy)
    local th, ac, hp, maxhp = PSTF_Stats(wCopy)
    note(string.format('Rotten William copy: thac0 %s, ac %s, hp %s/%s',
      tostring(th), tostring(ac), tostring(hp), tostring(maxhp)))
    check(th == 15 and ac == 6 and maxhp >= 30, 'the XQRWILL copy is not the buffed leader')
    PSTF_EvalAs(wCopy, 'Enemy()', 1)
    wStart, wStep = n, 0
    phase = 6
    return
  end

  if phase == 6 then
    watch(wCopy)
    local cnt = useCount[wCopy] or 0
    local _, _, hp, maxhp = PSTF_Stats(wCopy)
    if wStep == 0 and cnt >= 2 then
      note(string.format('Rotten William used Murk and Adder\'s Tear; party effects [%s]',
        tostring(PSTF_Effects(tno))))
      check(cnt == 2, 'Rotten William used ' .. tostring(cnt) .. ' items before being hurt, 2 wanted')
      local target = math.max(1, math.floor(maxhp * 0.6))
      wExpected = math.min(maxhp, target + 9)
      wStep = 1
      wPrevHp = hp
      PSTF_SetHp(wCopy, target, maxhp)
    elseif wStep == 1 and hp >= wExpected then
      note(string.format('Rotten William used his Clot Charm: %s of %s hp', tostring(hp), tostring(maxhp)))
      check(hp == wExpected, 'the Clot Charm healed ' .. tostring(hp - wPrevHp) .. ', 9 wanted')
      local target = math.max(1, math.floor(maxhp * 0.4))
      wExpected = math.min(maxhp, target + 18)
      wStep = 2
      wPrevHp = hp
      PSTF_SetHp(wCopy, target, maxhp)
    elseif wStep == 2 and hp >= wExpected then
      note(string.format('Rotten William used his Blood Charm: %s of %s hp', tostring(hp), tostring(maxhp)))
      check(hp == wExpected, 'the Blood Charm healed ' .. tostring(hp - wPrevHp) .. ', 18 wanted')
      local target = math.max(1, math.floor(maxhp * 0.2))
      wExpected = math.min(maxhp, target + 27)
      wStep = 3
      wPrevHp = hp
      PSTF_SetHp(wCopy, target, maxhp)
    elseif wStep == 3 and hp >= wExpected then
      note(string.format('Rotten William used his Heart Charm: %s of %s hp', tostring(hp), tostring(maxhp)))
      check(hp == wExpected, 'the Heart Charm healed ' .. tostring(hp - wPrevHp) .. ', 27 wanted')
      kill(wCopy)
      phase, spawnAt = 7, n + 5
      return
    end
    if n > wStart + 1100 then fail('Rotten William did not use his four items') end
    return
  end

  if phase == 7 then
    if n < spawnAt then return end
    spawn('XQRAMAG')
    phase = 8
    return
  end

  if phase == 8 then
    if n < findAt then return end
    local id = newId()
    if not id then
      if n > findAt + 100 then fail('no XQRAMAG copy spawned') end
      return
    end
    m1 = id
    local th, ac, hp, maxhp = PSTF_Stats(m1)
    local cls = PSTF_Class(m1)
    note(string.format('Razor Angel Mage: anim %X, class %s, thac0 %s, ac %s, hp %s/%s',
      PSTF_AnimId(m1, 1), tostring(cls), tostring(th), tostring(ac), tostring(hp), tostring(maxhp)))
    check(PSTF_AnimId(m1, 1) == 0xF03E, 'the Razor Angel Mage is not on the Hive dweller male body')
    check(cls == 1, 'the Razor Angel Mage is not a mage')
    check(th == 20 and ac == 8 and hp == 10 and maxhp == 10, 'the Razor Angel Mage stats are wrong')
    resetWatch(m1)
    PSTF_EvalAs(m1, 'Enemy()', 1)
    m1 = {id = m1, start = n, c0 = PSTF_Casts(m1)}
    phase = 9
    return
  end

  if phase == 9 then
    watch(m1.id)
    local casts = PSTF_Casts(m1.id) - m1.c0
    if casts >= 2 or n > m1.start + 700 then
      note(string.format('Razor Angel Mage cast %d spells', casts))
      check(casts == 2, 'the Razor Angel Mage cast ' .. tostring(casts) .. ' spells, 2 wanted')
      kill(m1.id)
      phase, spawnAt = 10, n + 5
    end
    return
  end

  if phase == 10 then
    if n < spawnAt then return end
    spawn('XQDAMAG')
    phase = 11
    return
  end

  if phase == 11 then
    if n < findAt then return end
    local id = newId()
    if not id then
      if n > findAt + 100 then fail('no XQDAMAG copy spawned') end
      return
    end
    m2 = id
    local th, ac, hp, maxhp = PSTF_Stats(m2)
    local cls = PSTF_Class(m2)
    note(string.format('Darkalley Shiv Mage: anim %X, class %s, thac0 %s, ac %s, hp %s/%s',
      PSTF_AnimId(m2, 1), tostring(cls), tostring(th), tostring(ac), tostring(hp), tostring(maxhp)))
    check(PSTF_AnimId(m2, 1) == 0xF05C, 'the Darkalley Shiv Mage is not on the Townie Wizard body')
    check(cls == 1, 'the Darkalley Shiv Mage is not a mage')
    check(th == 20 and ac == 8 and hp == 10 and maxhp == 10, 'the Darkalley Shiv Mage stats are wrong')
    resetWatch(m2)
    PSTF_EvalAs(m2, 'Enemy()', 1)
    m2 = {id = m2, start = n, c0 = PSTF_Casts(m2)}
    phase = 12
    return
  end

  if phase == 12 then
    watch(m2.id)
    local casts = PSTF_Casts(m2.id) - m2.c0
    if casts >= 2 or n > m2.start + 700 then
      note(string.format('Darkalley Shiv Mage cast %d spells', casts))
      check(casts == 2, 'the Darkalley Shiv Mage cast ' .. tostring(casts) .. ' spells, 2 wanted')
      kill(m2.id)
      phase = 13
    end
    return
  end

  if phase == 13 then
    finish('AR0301 leaders, items and both gang mages checked')
  end
end
