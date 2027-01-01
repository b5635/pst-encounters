-- The monsters' own immunities (GEAR in modgen.py) at work in the game: The Nameless One casts Horror at each creature by script. Those with the item
-- must not take it; of the three without, at least one must (a good saving throw stops it). Real time, party held; no hit points or stats are changed.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\gear.lua -Timeout 120
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'gear: ok|TEST FAIL'
-- The worn items are opcode 101 effects in the creature's own effect list, 173 is the poison one, 120 the weapon one; 98 is regeneration.
local LIST = {  -- code, name, horror works, opcodes it must have
  {'XQSKW', 'Skeleton Warrior', false, {101, 173}}, {'XQPLAG', 'Tarnished Sentry', false, {101, 120, 173}},
  {'XQBPIT', 'Pit Fiend', false, {101, 120, 173, 98}}, {'XQBMAR', 'Marilith', false, {101, 120, 173}},
  {'XQRMAE', 'Air Elemental', true, {120}}, {'XQSALF', 'Fire Salamander', true, {120}}, {'XQLIZE', 'Lizardman Elite', true, {}},
}
local n, tno, X, Y, i, t, id, bad, anyone = 0, nil, 0, 0, 0, 0, nil, '', false
local function note(s) PSTF_Note('gear: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function find(name)
  for a, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do if Infinity_FetchString(tonumber(ref)) == name then return tonumber(a) end end
end
function pstfTestTick()
  n = n + 1
  if n == 5 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) end
  if n < 10 then return end
  if i == 0 or t > 110 then
    if id then PSTF_EvalAs(id, 'DestroySelf()', 1) end
    i, t, id = i + 1, 0, nil
    if not LIST[i] then
      PSTF_Note(bad == '' and 'gear: ok' or 'TEST FAIL: gear:' .. bad)
      pstfTestTick = nil
      return
    end
    PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', LIST[i][1], X + 60, Y + 30), 1)
  end
  t = t + 1
  local L = LIST[i]
  if t == 20 then
    id = find(L[2])
    if not id then check(false, L[1] .. ' did not appear') t = 111 return end
    local ops = ' ' .. tostring(PSTF_Effects(id)):gsub(':[^;]*;', ' ')
    PSTF_EvalAs(id, 'Enemy()', 1)  -- the spell spares the caster's own side
    for _, op in ipairs(L[4]) do check(ops:find(' ' .. op .. ' ', 1, true), L[1] .. ' has no effect ' .. op) end
  elseif id and t < 90 and t % 20 == 5 then
    local x, y = PSTF_SpritePos(id, 1)
    PSTF_EvalAs(tno, string.format('ReallyForceSpellPoint([%d.%d],2213)', x, y), 1)  -- Horror four times over, as a saving throw stops one
  elseif t == 100 then
    local st = PSTF_State(id, 1)
    local scared = math.floor(st / 4) % 2 == 1  -- STATE_PANIC 0x4
    note(string.format('%s: state %X, %s', L[1], st, scared and 'frightened' or 'not frightened'))
    if not L[3] then check(not scared, L[1] .. ' can be frightened') end
    L.scared = scared
    anyone = anyone or (L[3] and scared)
    if i == #LIST then check(anyone, 'nobody was frightened, so this shows nothing') end
  end
end
