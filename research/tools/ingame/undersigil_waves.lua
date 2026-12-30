-- Undersigil component (19): the three sets of spawn points take turns from visit to visit, and the last wave is gone when
-- the next one comes, up to one creature per point: the game's own scripts leave those too
-- (compared 2026-12-30). Both hang on two variables of the area AR2000, Spawn_Set and Destroy_Cattys.
-- The party goes out through AR1100, whose script sets Current_Area at once; AR0100's takes longer, and until then
-- AR2000 makes no new wave.
-- Script check, not a difficulty test: the party is held and its hit points are reset. From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000990 -Lua D:\pst-encounters\research\tools\ingame\undersigil_waves.lua -Timeout 280
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'undersigil_waves: ok|TEST FAIL'
local SETS = {
  A = {{2143, 392}, {2266, 1396}, {3567, 923}, {4040, 1724}, {3360, 2780}, {1799, 2012}, {1342, 2492}},
  B = {{2436, 856}, {3160, 668}, {3244, 1746}, {4280, 2378}, {2644, 3144}, {504, 2314}, {1307, 1664}},
  C = {{2032, 1141}, {3003, 950}, {2733, 1895}, {2366, 2668}, {1682, 2962}, {522, 1730}}}
local NEXT = {A = 'B', B = 'C', C = 'A'}
local VISITS = 6
local n, tno, bad, state, mark, visit, last, waves, old = 0, nil, '', 'leave', 0, 0, nil, 0, {}
local function note(s) PSTF_Note('undersigil_waves: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function finish()
  check(waves >= 4, 'only ' .. waves .. ' visits with a wave')
  PSTF_Note(bad == '' and 'undersigil_waves: ok' or 'TEST FAIL: undersigil_waves:' .. bad)
  pstfTestTick = nil
end
local function look()
  local at, party, left, now = {A = 0, B = 0, C = 0}, {}, 0, {}
  for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then party[q] = true end end
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do
    id = tonumber(id)
    if not party[id] then
      local x, y = PSTF_SpritePos(id, 1)
      for k, spots in pairs(SETS) do
        for _, p in ipairs(spots) do
          if math.abs(x - p[1]) < 140 and math.abs(y - p[2]) < 110 then
            now[id] = true
            if old[id] then left = left + 1 else at[k] = at[k] + 1 end
          end
        end
      end
    end
  end
  note(string.format('visit %d: new: %d at set A, %d at set B, %d at set C; left of the old ones: %d', visit, at.A, at.B, at.C, left))
  old = now
  local set, total = nil, at.A + at.B + at.C
  for k, v in pairs(at) do if v > 0 and (not set or v > at[set]) then set = k end end
  if not set then check(visit == 1, 'visit ' .. visit .. ': no wave') return end
  waves = waves + 1
  if last then  -- the save's own old wave may still stand on the first visit
    check(left <= 7, 'visit ' .. visit .. ': an old wave is still there')
    check(total - at[set] <= 7, 'visit ' .. visit .. ': new creatures at two sets')  -- a reload gives leftovers new ids
    check(set == NEXT[last], 'visit ' .. visit .. ': set ' .. set .. ' after set ' .. last)
  end
  last = set
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 5 then return end
  if n % 5 == 0 then
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end
    end
  end
  if state == 'leave' then
    PSTF_EvalAs(tno, 'TeleportParty("AR1100",[2447.845],0)', 1)
    state, mark = 'home', n
  elseif state == 'home' then
    if PSTF_AreaRes() == 'AR1100' and n >= mark + 60 then
      PSTF_EvalAs(tno, 'TeleportParty("AR2000",[556.126],0)', 1)
      state, mark, visit = 'enter', n, visit + 1
    elseif n > mark + 400 then check(false, 'never reached AR1100') finish() end
  elseif PSTF_AreaRes() == 'AR2000' and n >= mark + 130 then
    look()
    if visit >= VISITS then finish() else state = 'leave' end
  elseif n > mark + 400 then check(false, 'never reached AR2000') finish() end
end
