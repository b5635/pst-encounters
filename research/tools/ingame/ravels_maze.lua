-- Ravel's Maze component (17). Placed: one of each of the six new creatures at its own spot, once, and not a second time after they
-- are gone. Wandering: the 13 trigit sections (5min_tree_spawn, script names trigit7..trigit19) are all there and are nearly all trigits,
-- a new one is one of the six.
-- Real time, party held (PSTF_TBC_NOFIGHT): nothing about the party or the enemies is changed.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000700032 -Lua D:\pst-encounters\research\tools\ingame\ravels_maze.lua -Timeout 200
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'ravels_maze: ok|TEST FAIL'
local PLACED = {['Fire Elemental'] = {1500, 1400}, ['Air Elemental'] = {1900, 900}, ['Water Elemental'] = {3150, 900},
                ['Shambling Mound'] = {3350, 1500}, ['Magma Elemental'] = {3900, 2050}, ['Earth Elemental'] = {3250, 2500}}
local SPOT, HOME, ROUNDS = {4400, 3452}, {750, 1022}, 8
local n, tno, bad, round, total = 0, nil, '', 0, 0
local state, at, arrived = 'start', 0, nil
local function note(s) PSTF_Note('ravels_maze: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function scan()  -- the wanderers by section, and everybody else of ours
  local walk, own = {}, {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    local idn, name = tonumber(id), Infinity_FetchString(tonumber(ref))
    local _, _, _, _, script = PSTF_Side(idn, 1)
    local num = script and tonumber(script:match('^trigit(%d+)$'))
    if num and num >= 7 and num <= 19 then walk[idn] = name
    elseif PLACED[name] then own[idn] = name end
  end
  return walk, own
end
local function finish(msg)
  note(msg)
  PSTF_Note(bad == '' and 'ravels_maze: ok' or 'TEST FAIL: ravels_maze:' .. bad)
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
      state, at = 'enter', n
      PSTF_EvalAs(tno, string.format('TeleportParty("AR0610",[%d.%d],0)', SPOT[1], SPOT[2]), 1)
    elseif n - at > 300 then finish('never reached AR0100') end
  elseif state == 'enter' then
    if PSTF_AreaRes() == 'AR0610' then state, arrived = 'scan', n
    elseif n - at > 300 then check(false, 'never reached AR0610') finish('stopped') end
  elseif state == 'scan' and n >= arrived + 60 then
    local walk, own = scan()
    local count, ours, mine, wrong = 0, 0, 0, ''
    for _, name in pairs(walk) do
      count = count + 1
      if PLACED[name] then ours = ours + 1 elseif name ~= 'Trigit' then wrong = wrong .. ' ' .. name end
    end
    local seen = {}
    for id, name in pairs(own) do
      mine = mine + 1
      seen[name] = (seen[name] or 0) + 1
      local x, y = PSTF_SpritePos(id, 1)
      if round == 1 then
        note(string.format('placed: %s at %d,%d', name, x, y))
        check(math.abs(x - PLACED[name][1]) < 60 and math.abs(y - PLACED[name][2]) < 60, name .. ' is not at its place')
      end
    end
    total = total + ours
    note(string.format('round %d: %d wandering, %d of them new; %d placed', round, count, ours, mine))
    check(count == 13, string.format('round %d: %d of the 13 trigit sections are present', round, count))
    check(wrong == '', 'wrong creature:' .. wrong)
    if round == 1 then
      for name in pairs(PLACED) do check(seen[name] == 1, (seen[name] or 0) .. ' ' .. name .. 's placed, not 1') end
    else check(mine == 0, 'round ' .. round .. ': the placed ones came again') end
    if round >= ROUNDS then
      -- 13 * 8 rolls at one in twelve: 9 expected; more than 24 has a chance below one in 10,000
      check(total > 0 and total <= 24, total .. ' new wanderers in ' .. ROUNDS .. ' rounds')
      return finish(string.format('%d new wanderers of %d', total, 13 * ROUNDS))
    end
    for id in pairs(walk) do PSTF_EvalAs(id, 'DestroySelf()', 1) end
    for id in pairs(own) do PSTF_EvalAs(id, 'DestroySelf()', 1) end
    state, at = 'wait', n
  elseif state == 'wait' and n >= at + 20 then round_start() end
end
