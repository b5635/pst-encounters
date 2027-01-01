-- Running away from an ambush: real time and turn-based, over all four sides of the maps, always with enemies alive, also with
-- a dead companion and with party members paralysed, hit by Infernal Orb or panicked (the leader too).
-- Checks: the travel cursor (34) shows over the exit; standing in the exit without a click does not leave; a real mouse click walks
-- the party there and brings everybody back to their street, with the controls working; the enemies of one visit are gone at the next visit to the same map.
-- Script check: the party's hit points are topped up so nobody dies on the way. Do not judge difficulty by it.
-- From D:\pst-ee-forever:
--   tools\with_ini.ps1 -Set 'gameplay.enemy_items=0' -Run { tools\itest.ps1 -Save 000000126
--     -Lua D:\pst-encounters\research\tools\ingame\flee.lua -Timeout 500 -Env @{PSTF_TEST_TICK='1'} -Until 'flee: ok|TEST FAIL' }
-- (the enemies' charms off: one that stuns the selected character leaves nobody to click with)
local CASES = {  -- map, exit, turn-based, what happens to the fourth companion on the way (SPWI502 paralyses for 7 s, no save)
  {9501, 'LeaveS', 0}, {9509, 'LeaveN', 0}, {9509, 'LeaveE', 1}, {9506, 'LeaveW', 1},
  {9501, 'LeaveS', 1, 'ApplySpellRES("SPWI502",Myself)'}, {9501, 'LeaveS', 0, 'ApplySpellRES("SPWI502",Myself)'},
  {9501, 'LeaveS', 0, 'Kill(Myself)'},
  -- everyone but the fourth is hit, the leader too: the Tiefling Hexer's Infernal Orb (SPWI218) does this
  {9501, 'LeaveS', 0, 'ApplySpellRES("SPWI502",Myself)', {0, 1, 2}}, {9501, 'LeaveS', 1, 'ApplySpellRES("SPWI502",Myself)', {0, 1, 2}},
  {9501, 'LeaveS', 0, 'ApplySpellRES("SPWI218",Myself)', {0, 1, 2}},
  {9501, 'LeaveS', 0, 'ApplySpellRES("SPWI213",Myself)', {0, 1, 2, 0, 1, 2, 0, 1, 2}},  -- Horror, a few times: it can be saved against
  {9501, 'LeaveS', 1, 'ApplySpellRES("SPWI213",Myself)', {0, 1, 2, 0, 1, 2, 0, 1, 2}},
}
local GROUP, HOLD, CURSOR = 10, 170, 34
local n, i, step, t, bad, street, reg, shape, shapes, old, clicks = 0, 0, 'next', 0, 0, nil, nil, -1, {}, 0, 0
local dead
local function eval(s) PSTF_EvalAs(PSTF_PartyId(0), s, 1) end
local function set(k, v) eval(string.format('SetGlobal("%s","GLOBAL",%d)', k, v)) end
local function note(s) PSTF_Note('flee: ' .. s) end
local function fail(s) bad = bad + 1 note('BAD: case ' .. i .. ': ' .. s) end
local function go(s) step, t = s, 0 end
local function others()
  local mine, out = {}, {}
  for k = 0, 7 do mine[PSTF_PartyId(k) or -1] = true end
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do
    id = tonumber(id)
    if not mine[id] then out[#out + 1] = id end
  end
  return out
end
local function region(name)
  for nm, x, y in string.gmatch(PSTF_Regions(), '%a+:%-?%d+:%-?%d+:([^:]*):[^:]*:(%-?%d+),(%-?%d+);') do
    if nm == name then return {tonumber(x), tonumber(y)} end
  end
end
local function finish()
  PSTF_CombatMode(0)
  PSTF_Note(bad == 0 and 'flee: ok' or 'TEST FAIL: flee: ' .. bad .. ' problems')
  pstfTestTick = nil
end
PSTF_CombatMode(0)
function pstfTestTick()
  n, t = n + 1, t + 1
  if n < 20 then return end
  if n % 5 == 0 then for k = 0, 7 do local q = PSTF_PartyId(k) if q and q ~= -1 and q ~= dead then PSTF_SetHp(q, 900, 900) end end end
  local here, c = PSTF_AreaRes(), CASES[i]
  if step == 'next' then
    street = street or here
    i, clicks = i + 1, 0
    if not CASES[i] then return finish() end
    PSTF_CombatMode(CASES[i][3])
    go('force')
  elseif step == 'force' then
    if t == 1 then set('XQ_FORCEMAP', c[1]) end
    if t == 6 then set('XQ_FORCE', GROUP) go('travel') end
  elseif step == 'travel' then
    if here == 'AR' .. c[1] then go('land')
    elseif t > 900 then fail('no ambush, still in ' .. here) finish() end
  elseif step == 'land' and t == 1 then  -- before the new group comes
    old = #others()
    for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
      for _, o in ipairs(others()) do if o == tonumber(id) then note('left: ' .. tostring(Infinity_FetchString(tonumber(ref))) .. ' ' .. id) end end
    end
  elseif step == 'land' and t == HOLD then
    local foes = others()
    note(string.format('case %d: %s %s, turn-based %d, %d enemies, %d left from an earlier visit', i, here, c[2], c[3], #foes, old))
    if #foes == 0 then fail('nobody came') end
    if old > 0 then fail('enemies of the last visit are still here') end
    reg = region(c[2])
    if not reg then fail('no region ' .. c[2]) finish() return end
    if c[2] == 'LeaveW' then reg[1] = reg[1] + 60 end  -- beside the portraits, not under them
    if i == 1 then
      eval('JumpToPoint([744.942])')
      go('stand')
    else go('hover') end
  elseif step == 'stand' then  -- in the exit, but nobody clicked on it
    if here ~= 'AR' .. c[1] then fail('left without a click') go('next')
    elseif t == 60 then eval('JumpToPoint([648.486])') go('hover') end
  elseif step == 'hover' then
    if t == 20 then
      if c[3] == 1 and not select(3, PSTF_TbcCurrent()) then t = 19 return end  -- nobody is selected in an enemy's turn
      PSTF_CenterAt(reg[1], reg[2])
      shape = -1
    elseif t > 30 and t % 8 == 0 and shape ~= CURSOR then  -- small moves: the engine picks what is under a mouse that moves
      PSTF_Input(string.format('world %d %d', reg[1] + t % 3 * 4, reg[2]))
    elseif t > 30 and shape ~= CURSOR then
      shape = select(3, PSTF_AttackCursor())
      shapes[shape] = true
    end
    if t == 90 or (t > 30 and shape == CURSOR) then
      local l = {}
      for k in pairs(shapes) do l[#l + 1] = k end
      note(string.format('case %d: cursors over %d,%d: %s', i, reg[1], reg[2], table.concat(l, ' ')))
      if shape ~= CURSOR then fail('no travel cursor') end
      shapes = {}
      go('click')
    end
  elseif step == 'click' then
    if here == street then
      note(string.format('case %d: back in %s after %d ticks and %d clicks', i, here, t, clicks))
      go('home')
      return
    end
    if c[5] and t == 60 then
      local l = {}
      for k = 0, 3 do l[#l + 1] = PSTF_State(PSTF_PartyId(k)) end
      note('case ' .. i .. ': states ' .. table.concat(l, ' '))
    end
    if t > 1800 then fail('did not get away') finish() return end
    if c[4] and t == 25 then
      for _, slot in ipairs(c[5] or {3}) do
        local who = PSTF_PartyId(slot)
        if c[4]:find('Kill') then dead = who end
        PSTF_EvalAs(who, c[4], 1)
      end
      note('case ' .. i .. ': ' .. c[4])
    end
    local _, _, party = PSTF_TbcCurrent()
    local yes = c[3] == 0 and t == 1 or c[3] == 1 and party and t % 120 == 1
    if yes then
      clicks = clicks + 1
      PSTF_CenterAt(reg[1], reg[2])
      local d = clicks % 5 * 40 - 40  -- along the edge: who ended his turn there is in front of the exit
      local x, y = reg[1], reg[2]
      if c[2] == 'LeaveN' or c[2] == 'LeaveS' then x = x + d else y = y + d end
      PSTF_Input(string.format('wait 200; world %d %d; wait 250; click 1', x, y))
    elseif c[3] == 1 and party and t % 120 == 110 then PSTF_EndTurn() end
  elseif step == 'home' then
    if here ~= street then fail('moved again to ' .. here) finish() return end
    if t == 90 then
      local away = 0
      for k = 0, 7 do
        local q = PSTF_PartyId(k)
        if q and q ~= -1 and PSTF_AreaRes(q) ~= street then away = away + 1 note('slot ' .. k .. ' is in ' .. tostring(PSTF_AreaRes(q))) end
      end
      note(string.format('case %d: %d left behind, cutscene mode %d, turns running %s', i, away, PSTF_Cutscene(), tostring(PSTF_TbcCurrent())))
      if away > 0 then fail(away .. ' of the party left behind') finish() return end
      if PSTF_Cutscene() ~= 0 then fail('cutscene mode is still on') finish() return end
      if PSTF_TbcCurrent() ~= -1 then fail('the fight goes on in the street') end
      go('next')
    end
  end
end
