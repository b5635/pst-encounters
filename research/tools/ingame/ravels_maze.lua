-- Ravel's Maze component (17): the 13 wandering trigit sections (5min_tree_spawn, script names trigit7..trigit19)
-- spawn one of six new creatures one time in four, picked at random, the rest trigits. Identifies them by script
-- name, checks the creature is one of the six, and re-enters the area until every kind has shown up.
-- Real time, party held (PSTF_TBC_NOFIGHT): nothing about the party or the enemies is changed.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000700032 -Lua D:\pst-encounters\research\tools\ingame\ravels_maze.lua -Timeout 320
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'ravels_maze: ok|TEST FAIL'
local NEW = {['Shambling Mound'] = true, ['Fire Elemental'] = true, ['Magma Elemental'] = true,
             ['Water Elemental'] = true, ['Air Elemental'] = true, ['Earth Elemental'] = true}
local SPOT, HOME, ROUNDS = {4400, 3452}, {750, 1022}, 16
local n, tno, bad, round, seen = 0, nil, '', 0, {}
local state, at, arrived = 'start', 0, nil
local function note(s) PSTF_Note('ravels_maze: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function rounds()
  local out = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    local idn = tonumber(id)
    local _, _, _, _, script = PSTF_Side(idn, 1)
    local num = script and tonumber(script:match('^trigit(%d+)$'))
    if num and num >= 7 and num <= 19 then
      out[idn] = { name = Infinity_FetchString(tonumber(ref)), num = num, script = script }
    end
  end
  return out
end
local function finish(msg)
  note(msg)
  PSTF_Note((bad == '' and 'ravels_maze: ok' or ('TEST FAIL: ravels_maze:' .. bad)) .. (msg and (' (' .. msg .. ')') or ''))
  pstfTestTick = nil
end
local function round_start()
  round = round + 1
  state, at, arrived = 'home', n, nil
  PSTF_EvalAs(tno, string.format('TeleportParty("AR0100",[%d.%d],0)', HOME[1], HOME[2]), 1)
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 5 then return end
  if n == 5 then round_start() return end
  if state == 'home' then
    if PSTF_AreaRes() == 'AR0100' then
      state, arrived = 'enter', n
      PSTF_EvalAs(tno, string.format('TeleportParty("AR0610",[%d.%d],0)', SPOT[1], SPOT[2]), 1)
    elseif n - at > 300 then finish('never reached AR0100') end
    return
  end
  if state == 'enter' then
    if PSTF_AreaRes() == 'AR0610' then
      state, arrived = 'scan', n
    elseif n - at > 300 then finish('never reached AR0610') end
    return
  end
  if state == 'scan' and n >= arrived + 60 then
    local as, count, ours, wrong = rounds(), 0, 0, ''
    for id, a in pairs(as) do
      count = count + 1
      if a.name == 'Trigit' then
        -- the ordinary three-in-four
      elseif NEW[a.name] then
        ours = ours + 1
        if not seen[a.name] then
          seen[a.name] = true
          note(string.format('round %d: %s at %s', round, a.name, a.script))
        end
      else
        wrong = wrong .. string.format(' %s at %s', a.name, a.script)
      end
    end
    check(count == 13, string.format('round %d: %d of the 13 trigit sections are present', round, count))
    check(wrong == '', 'wrong creature for its section:' .. wrong)
    local missing = {}
    for _, name in ipairs({'Shambling Mound', 'Fire Elemental', 'Magma Elemental', 'Water Elemental',
                           'Air Elemental', 'Earth Elemental'}) do
      if not seen[name] then missing[#missing + 1] = name end
    end
    note(string.format('round %d: %d trigits, %d new; still unseen: %s', round, count - ours, ours,
                       #missing > 0 and table.concat(missing, ', ') or 'none'))
    if #missing == 0 then finish(string.format('all six seen in %d rounds', round)) return end
    if round >= ROUNDS then finish('not all six seen after ' .. ROUNDS .. ' rounds') return end
    for id in pairs(as) do PSTF_EvalAs(id, 'DestroySelf()', 1) end
    state, at = 'wait', n
    return
  end
  if state == 'wait' and n >= at + 20 then round_start() end
end
