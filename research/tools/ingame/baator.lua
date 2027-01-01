-- Baator and the Outlands component (23): the four new fiends exist under their names, the Outlands squads come once, the three
-- groups placed in Baator are there on the first visit and stay without a second set, and Baator's spawn scripts field only the game's
-- own squads, leave some points empty, take turns between their two sets of points and clear the last wave, up to one creature per point.
-- From the Outlands a wave is cut to about that many right after it appears; the game's own scripts do the same (compared
-- 2026-12-30).
-- Script check, not a difficulty test: the party is held and its hit points are reset. From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000700182 -Lua D:\pst-encounters\research\tools\ingame\baator.lua -Timeout 280
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'baator: ok|TEST FAIL'
local CRE = {{'XQBHRN', 'Horned Devil'}, {'XQBPIT', 'Pit Fiend'}, {'XQBMAR', 'Marilith'}, {'XQBFIR', 'Fire Elemental'}}
local FIEND = {['Horned Devil'] = 1, ['Pit Fiend'] = 1, ['Marilith'] = 1, ['Fire Elemental'] = 1, ['Cornugon'] = 0,
  ['Red Abishai'] = 0, ['Green Abishai'] = 0, ['Black Abishai'] = 0, ['Nupperibo'] = 0, ['Lemure'] = 0}
local SETS = {
  A = {{2026, 778}, {3608, 2183}, {1574, 2653}, {2326, 1745}, {3021, 316}, {4445, 992}},
  B = {{1201, 535}, {2908, 1066}, {3882, 484}, {952, 2384}, {2731, 2463}, {2014, 1336}}}
local PLACED = {{'Horned Devil', 2480, 1180}, {'Horned Devil', 3100, 2130}, {'Fire Elemental', 4150, 600}, {'Fire Elemental', 4270, 640}}
local VISITS = 8
local empty, full = 0, 0
local n, tno, bad, X, Y, before = 0, nil, '', 0, 0, {}
local state, mark, visit, lastset, total, out1 = 'names', 0, 0, nil, {}, nil
local function note(s) PSTF_Note('baator: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function actors()
  local t = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do t[tonumber(id)] = Infinity_FetchString(tonumber(ref)) end
  return t
end
local function go(area, x, y) PSTF_EvalAs(tno, string.format('TeleportParty("%s",[%d.%d],0)', area, x, y), 1) end
local function finish()
  local s = ''
  for k, v in pairs(total) do s = s .. ' ' .. v .. ' ' .. k .. ',' end
  note('all visits:' .. s)
  PSTF_Note(bad == '' and 'baator: ok' or 'TEST FAIL: baator:' .. bad)
  pstfTestTick = nil
end
local function outlands()
  local c = {}
  for _, name in pairs(actors()) do if FIEND[name] then c[name] = (c[name] or 0) + 1 end end
  local s = string.format('%d fire elementals, %d horned devils, %d red abishai, %d mariliths',
    c['Fire Elemental'] or 0, c['Horned Devil'] or 0, c['Red Abishai'] or 0, c['Marilith'] or 0)
  if s ~= out1 then note('Outlands: ' .. s) end
  check(s == '2 fire elementals, 1 horned devils, 2 red abishai, 0 mariliths', 'Outlands visit ' .. (visit + 1) .. ': ' .. s)
  out1 = s
end
-- One tick in Baator: whoever was not there a tick ago is the new wave, and stands on its points. True = the wave is noted.
local seen, first, at, names, old = nil, nil, nil, nil, nil
local function baator()
  local now, left = {}, 0
  for id, name in pairs(actors()) do if FIEND[name] then now[id] = name end end
  if not seen then seen, first, at, names, old = {}, nil, {A = 0, B = 0}, {}, now for id in pairs(now) do seen[id] = true end return end
  for id, name in pairs(now) do
    if not seen[id] then
      first = first or n
      local x, y = PSTF_SpritePos(id, 1)
      if FIEND[name] == 0 then
        for k, spots in pairs(SETS) do
          for i, p in ipairs(spots) do
            if math.abs(x - p[1]) < 140 and math.abs(y - p[2]) < 110 then at[k] = at[k] + 1 at[k .. i] = true end
          end
        end
      end
      names[name] = (names[name] or 0) + 1
      total[name] = (total[name] or 0) + 1
      seen[id] = name
    end
  end
  if not first or n < first + 60 then return end  -- the clean-up takes about 30 ticks
  local ours, hit = 0, 0
  for id, name in pairs(now) do
    if FIEND[name] == 1 then
      ours = ours + 1
      local x, y = PSTF_SpritePos(id, 1)
      for _, p in ipairs(PLACED) do if p[1] == name and math.abs(x - p[2]) < 250 and math.abs(y - p[3]) < 200 then hit = hit + 1 break end end
    end
  end
  note(string.format('visit %d: %d placed fiends, %d at their places', visit, ours, hit))
  check(ours == 4 and (visit > 1 or hit == 4), 'visit ' .. visit .. ': ' .. ours .. ' of our fiends in Baator, ' .. hit .. ' at their places, not 4')
  local px, py = PSTF_SpritePos(tno, 1)
  for id in pairs(old) do  -- the game keeps those who stand near the party: !Range([PC],30)
    if now[id] then
      local x, y = PSTF_SpritePos(id, 1)
      if math.sqrt((x - px) ^ 2 + (y - py) ^ 2) > 700 then left = left + 1 end
    end
  end
  local s = ''
  for k, v in pairs(names) do s = s .. ' ' .. v .. ' ' .. k .. ',' end
  note(string.format('visit %d: %d left of the old wave; new: %d at set A, %d at set B:%s', visit, left, at.A, at.B, s))
  local set = at.A > at.B and 'A' or 'B'
  for i = 1, 6 do if at[set .. i] then full = full + 1 else empty = empty + 1 end end
  check(left <= 6, 'visit ' .. visit .. ': the last wave is still there')
  check(at.A + at.B >= 1 and math.min(at.A, at.B) == 0, 'visit ' .. visit .. ': squads on no point, or on both sets')
  if lastset then check(set ~= lastset, 'visit ' .. visit .. ': set ' .. set .. ' twice in a row') end
  lastset, seen = set, nil
  return true
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) end
  if n < 5 then return end
  if n % 5 == 0 then
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end
    end
  end
  if state == 'names' then
    local i, r = math.floor((n - 5) / 8) + 1, (n - 5) % 8
    if i > #CRE then state, mark = 'leave', n return end
    if r == 0 then
      before = actors()
      PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', CRE[i][1], math.floor(X + 60), math.floor(Y + 60)), 1)
    elseif r == 5 then
      local got
      for id, name in pairs(actors()) do
        if not before[id] and name == CRE[i][2] then
          got = true
          note(string.format('%s: hp %s', name, tostring(select(3, PSTF_SpritePos(id, 1)))))
          PSTF_EvalAs(id, 'DestroySelf()', 1)
        end
      end
      check(got, 'no ' .. CRE[i][2] .. ' from ' .. CRE[i][1])
    end
  elseif state == 'leave' then
    if n == mark + 5 then go('AR1100', 2447, 845) end
    if PSTF_AreaRes() == 'AR1100' and n >= mark + 60 then
      outlands()
      go('AR1000', 718, 413)
      state, mark, visit = 'enter', n, visit + 1
    elseif n > mark + 400 then check(false, 'never reached AR1100') finish() end
  elseif state == 'enter' then
    if PSTF_AreaRes() == 'AR1000' and n >= mark + 10 and baator() then
      if visit >= VISITS then
        note(string.format('%d points with a squad, %d empty', full, empty))
        check(empty > 0 and full > empty, 'empty points: ' .. empty .. ' of ' .. empty + full)
        check(not total['Pit Fiend'] and not total['Marilith'], 'a pit fiend or a marilith in the random squads')
        finish()
      else state, mark = 'leave', n end
    elseif n > mark + 400 then check(false, 'visit ' .. visit .. ': no wave') finish() end
  end
end
