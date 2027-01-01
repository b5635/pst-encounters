-- Undersigil component (19): entering AR2000 uses the new spawn scripts, the game's own six placed creatures stay, and
-- every new creature that turns up is one the party's level and the script set allow. The game advances its area
-- script in steps, so the test re-enters AR2000 until a wave appears (the first two entries usually create nothing).
-- The party is held; nothing about it or the enemies is changed. Use a low-level save for the level-6 pool and
-- 000000990 for the level-9 pool.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000990 -Lua D:\pst-encounters\research\tools\ingame\undersigil.lua -Timeout 300
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'undersigil: ok|TEST FAIL'
local TIER = {['Larval Worm'] = 6, ['Trelon'] = 6, ['Black Beetle'] = 6, ['Copper Beetle'] = 6,
              ['Lizardman'] = 6, ['Lizardman Elite'] = 6, ['Undersigil Raider'] = 6,
              ['Lizardman Shaman'] = 7, ['Orog'] = 7, ['Orog Elite'] = 7, ['Orog Chieftain'] = 7,
              ['Fire Salamander'] = 7, ['Frost Salamander'] = 7, ['Minotaur'] = 7,
              ['Undersigil Battlemage'] = 7, ['Undersigil Cleric'] = 7, ['Undersigil Marauder'] = 7,
              ['Rhinoceros Beetle'] = 8, ['Lizardman Brute'] = 8,
              ['Greater Glabrezu'] = 9}
-- The Demogorgon and Minotaur Lord CREs stay installed but are not in the spawn tables, so they are not allowed here.
local DEEP = {['Greater Glabrezu'] = true}
local WORM_BASE = {{1016, 719}, {1064, 754}, {972, 753}, {989, 792}, {1064, 799}}
local SPOT, MAXVISITS = {556, 126}, 6
local n, tno, band, bad, state, mark, arrived, phase, visits = 0, nil, 0, '', 'leave', 0, nil, 1, 0
local seen = {}
local function note(s) PSTF_Note('undersigil: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function party()
  local t = {}
  for i = 0, 7 do
    local q = PSTF_PartyId(i)
    if q and q ~= -1 then t[q] = true end
  end
  return t
end
local function isbase(name, x, y)
  if name == 'Sohmien' then return true end
  if name == 'Marilith' then return band >= 9 and math.abs(x - 3700) < 250 and math.abs(y - 3150) < 200 end  -- the boss, not rolled
  if name == 'Larval Worm' then
    for _, p in ipairs(WORM_BASE) do
      if math.abs(x - p[1]) < 30 and math.abs(y - p[2]) < 30 then return true end
    end
  end
  return false
end
local function allowed(name, deep)
  local t = TIER[name]
  if not t or t > band then return false end
  if DEEP[name] and not deep then return false end
  return true
end
-- LevelPartyGT's average of the party, each member's highest class level (IESDP psteetriggers.htm).
local function party_average()
  local sum, count = 0, 0
  for i = 0, 7 do
    local q = PSTF_PartyId(i)
    if q and q ~= -1 then
      local best = 0
      for v in string.gmatch(tostring(PSTF_Stat(q, 34, 68, 69)), '-?%d+') do
        local x = tonumber(v) or 0
        if x > best then best = x end
      end
      sum, count = sum + best, count + 1
    end
  end
  return sum / math.max(count, 1)
end
local function freshcount(prev)
  local p, count = party(), 0
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    local idn, name = tonumber(id), Infinity_FetchString(tonumber(ref))
    if not p[idn] then
      local x, y = PSTF_SpritePos(idn, 1)
      if not isbase(name, x, y) and not prev[idn] then count = count + 1 end
    end
  end
  return count
end
local function scan(deep, prev)
  local cur, fresh, names, bases, p, high = {}, 0, {}, 0, party(), 0
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    local idn, name = tonumber(id), Infinity_FetchString(tonumber(ref))
    if not p[idn] then
      local x, y = PSTF_SpritePos(idn, 1)
      if isbase(name, x, y) then
        bases = bases + 1
      else
        cur[idn] = true
        if not prev[idn] then
          fresh = fresh + 1
          names[#names + 1] = name
          if (TIER[name] or 0) > 6 then high = high + 1 end
        end
        if not allowed(name, deep) then
          check(false, string.format('%s is not allowed at party band %d%s', tostring(name), band, deep and ' (deep)' or ''))
        end
      end
    end
  end
  local min = band >= 8 and 7 or 14
  check(fresh >= min, string.format('only %d of at least %d new creatures appeared', fresh, min))
  if band >= 9 then check(high > 0, 'no high-level creature appeared at party band 9') end
  note(string.format('party band %d, %s script: %d new creatures, %d placed creatures stay, %s',
    band, deep and 'A/B/C' or 'EA/EB/EC', fresh, bases, table.concat(names, ', ')))
  return cur, fresh
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 5 then return end
  if band == 0 then
    local avg = party_average()
    band = avg <= 6 and 6 or avg <= 7 and 7 or avg <= 8 and 8 or 9
    note(string.format('party average level %.1f, band %d', avg, band))
  end
  if state == 'leave' then
    if phase == 1 then
      PSTF_EvalAs(tno, 'SetGlobal("AR0901_Visited","GLOBAL",0)', 1)
    else
      PSTF_EvalAs(tno, 'SetGlobal("AR0901_Visited","GLOBAL",1)', 1)
    end
    PSTF_EvalAs(tno, 'TeleportParty("AR0100",[750.1022],0)', 1)
    state, mark = 'home', n
  elseif state == 'home' then
    if n >= mark + 15 then
      PSTF_EvalAs(tno, string.format('TeleportParty("AR2000",[%d.%d],0)', SPOT[1], SPOT[2]), 1)
      state, mark, arrived = 'enter', n, nil
    end
  elseif state == 'enter' then
    if PSTF_AreaRes() == 'AR2000' then
      if not arrived then arrived = n end
      if n >= arrived + 100 then
        if freshcount(phase == 1 and {} or seen) > 0 then
          seen = scan(phase == 2, phase == 1 and {} or seen)
          if phase == 1 then
            phase, visits, state = 2, 0, 'leave'
          else
            state = 'done'
          end
        else
          visits = visits + 1
          if visits >= MAXVISITS then
            check(false, string.format('no new creatures appeared in AR2000 (phase %d, %d visits)', phase, visits))
            state = 'done'
          else
            state = 'leave'
          end
        end
      end
    elseif n - mark > 300 then
      check(false, 'never reached AR2000')
      state = 'done'
    end
  end
  if state == 'done' then
    PSTF_Note(bad == '' and 'undersigil: ok' or ('TEST FAIL: undersigil:' .. bad))
    pstfTestTick = nil
  end
end
