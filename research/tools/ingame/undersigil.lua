-- Undersigil component (19): entering AR2000 uses the new spawn scripts, the game's own six placed creatures stay, and
-- every new creature that turns up is one the party's level and the script set allow. The party is held; nothing about
-- it or the enemies is changed. Use a low-level save to check the level-6 pool and 000000990 for the level-9 pool.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000990 -Lua D:\pst-encounters\research\tools\ingame\undersigil.lua -Timeout 200
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'undersigil: ok|TEST FAIL'
local TIER = {['Larval Worm'] = 6, ['Trelon'] = 6, ['Black Beetle'] = 6, ['Copper Beetle'] = 6,
              ['Lizardman'] = 6, ['Lizardman Elite'] = 6, ['Undersigil Raider'] = 6,
              ['Lizardman Shaman'] = 7, ['Orog'] = 7, ['Orog Elite'] = 7, ['Orog Chieftain'] = 7,
              ['Fire Salamander'] = 7, ['Frost Salamander'] = 7, ['Minotaur'] = 7,
              ['Undersigil Battlemage'] = 7, ['Undersigil Cleric'] = 7, ['Undersigil Marauder'] = 7,
              ['Rhinoceros Beetle'] = 8, ['Lizardman Brute'] = 8,
              ['Minotaur Lord'] = 9, ['Marilith'] = 9, ['Greater Glabrezu'] = 9, ['Demogorgon'] = 9}
local DEEP = {['Greater Glabrezu'] = true, ['Demogorgon'] = true}
local WORM_BASE = {{1016, 719}, {1064, 754}, {972, 753}, {989, 792}, {1064, 799}}
local SPOT = {556, 126}
local n, tno, band, bad, state, mark, arrived = 0, nil, 0, '', 'home0', 0, nil
local seen, shallowN = {}, 0
local function note(s) PSTF_Note('undersigil: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function isbase(name, x, y)
  if name == 'Sohmien' then return true end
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
local function scan(deep, prev)
  local cur, fresh, names, bases = {}, 0, {}, 0
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    local idn, name = tonumber(id), Infinity_FetchString(tonumber(ref))
    local x, y = PSTF_SpritePos(idn, 1)
    if isbase(name, x, y) then
      bases = bases + 1
    else
      cur[idn] = true
      if not prev[idn] then fresh = fresh + 1; names[#names + 1] = name end
      if not allowed(name, deep) then
        check(false, string.format('%s is not allowed at level band %d%s', tostring(name), band, deep and ' (deep)' or ''))
      end
    end
  end
  local min = band >= 8 and 7 or 14
  check(fresh >= min, string.format('only %d of at least %d new creatures appeared', fresh, min))
  note(string.format('level band %d, %s script: %d new creatures, %d placed creatures stay, %s',
    band, deep and 'A/B/C' or 'EA/EB/EC', fresh, bases, table.concat(names, ', ')))
  return cur, fresh
end
function pstfTestTick()
  n = n + 1
  if n == 2 then
    tno = PSTF_PartyId(0)
    local lvl = tonumber(PSTF_Stat(tno, 34)) or 1
    band = lvl <= 6 and 6 or lvl == 7 and 7 or lvl == 8 and 8 or 9
  end
  if n < 5 then return end
  if state == 'home0' then
    PSTF_EvalAs(tno, 'SetGlobal("GLOBALAR0901_Visited","GLOBAL",0)', 1)
    PSTF_EvalAs(tno, 'SetGlobal("AR2000Spawn_Set","GLOBAL",0)', 1)
    PSTF_EvalAs(tno, string.format('TeleportParty("AR0100",[750.1022],0)'), 1)
    state, mark = 'home0_wait', n
  elseif state == 'home0_wait' then
    if n >= mark + 20 then
      PSTF_EvalAs(tno, string.format('TeleportParty("AR2000",[%d.%d],0)', SPOT[1], SPOT[2]), 1)
      state, mark, arrived = 'enter1', n, nil
    end
  elseif state == 'enter1' then
    if PSTF_AreaRes() == 'AR2000' then
      if not arrived then arrived = n end
      if n >= arrived + 60 then
        seen, shallowN = scan(false, {})
        PSTF_EvalAs(tno, 'SetGlobal("GLOBALAR0901_Visited","GLOBAL",1)', 1)
        PSTF_EvalAs(tno, 'SetGlobal("AR2000Spawn_Set","GLOBAL",0)', 1)
        PSTF_EvalAs(tno, string.format('TeleportParty("AR0100",[750.1022],0)'), 1)
        state, mark = 'home1', n
      end
    elseif n - mark > 300 then
      check(false, 'never reached AR2000 the first time')
      state = 'done'
    end
  elseif state == 'home1' then
    if n >= mark + 20 then
      PSTF_EvalAs(tno, string.format('TeleportParty("AR2000",[%d.%d],0)', SPOT[1], SPOT[2]), 1)
      state, mark, arrived = 'enter2', n, nil
    end
  elseif state == 'enter2' then
    if PSTF_AreaRes() == 'AR2000' then
      if not arrived then arrived = n end
      if n >= arrived + 60 then
        scan(true, seen)
        state = 'done'
      end
    elseif n - mark > 300 then
      check(false, 'never reached AR2000 the second time')
      state = 'done'
    end
  end
  if state == 'done' then
    PSTF_Note(bad == '' and 'undersigil: ok' or ('TEST FAIL: undersigil:' .. bad))
    pstfTestTick = nil
  end
end
