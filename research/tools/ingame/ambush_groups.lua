-- Every ambush group once, by its XQ_FORCE code, each on another of the 8 ambush maps. Started from the street as a player gets it.
-- Checks: the right map; somebody came; nobody who is not in the group's lists; all of them turn hostile after the waylaid line;
-- all of them walk up, attack or cast within 12 s; the party is back in the street afterwards.
-- Cranium Rats may stand still: they keep back while the one that casts is alive (rats.lua tests that).
-- Script check: the party's hit points are topped up so nobody dies on the way. The enemies are not changed. Do not judge difficulty by it.
-- After a change to the groups, copy the names over from modgen.py (G).
-- From D:\pst-ee-forever, once with a low-level save and once with 000000990 (level band 9):
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\ambush_groups.lua -Timeout 600
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'ambush_groups: ok|TEST FAIL'
PSTF_CombatMode(0)
local GROUPS = {
  {10, 'Cutthroats', {['Hive Boss']=1, ['Hive Cutthroat']=1, ['Hired Thug']=1}},
  {20, 'Collectors', {['Hired Thug']=1, ['Corpse Collector']=1}},
  {31, 'Hedge wizard, animated armour', {['Hedge Wizard']=1, ['Hedge Wizard Adept']=1, ['Hired Thug']=1, ['Animated Armour']=1, ['Tarnished Sentry']=1}},
  {32, 'Hedge wizard, earth', {['Hedge Wizard']=1, ['Hedge Wizard Adept']=1, ['Hired Thug']=1, ['Lesser Earth Elemental']=1, ['Earth Elemental']=1}},
  {33, 'Hedge wizard, air', {['Hedge Wizard']=1, ['Hedge Wizard Adept']=1, ['Hired Thug']=1, ['Lesser Air Elemental']=1, ['Air Elemental']=1}},
  {50, 'Xaositects', {['Xaositect Chaos Caster']=1, ['Xaositect Tiefling']=1, ['Xaositect Brawler']=1, ['Xaositect Thug']=1, ['Xaositect Bruiser']=1}},
  {60, 'Rat swarm', {['Wererat']=1, ['Wererat Priest']=1, ['Cranium Rat']=1}},
  {80, 'Shadows', {['Hive Shadow']=1}},
  {90, 'Ghouls', {['Ghoul']=1}},
  {130, 'Yuan-ti flesh traders', {['Yuan-ti Flesh Trader']=1, ['Yuan-ti Abomination']=1, ['Hive Cutthroat']=1}},
  {140, 'Tieflings', {['Tiefling Hexer']=1, ['Tiefling Blademaster']=1, ['Tiefling Cutthroat']=1}},
  {150, 'Necromancer', {['Necromancer']=1, ['Skeleton Priest']=1, ['Skeleton']=1, ['Bone Worker']=1, ['Skeleton Warrior']=1, ['Bone Fiend']=1}},
  {161, 'Bounty hunters, orog band', {['Orog Elite']=1, ['Orog Chieftain']=1, ['Orog']=1}},
  {162, 'Bounty hunters, mixed company', {['Bounty Hunter Mage']=1, ['Bounty Hunter Priest']=1, ['Orog Chieftain']=1, ['Orog']=1, ['Orog Elite']=1, ['Thokola Bounty Hunter']=1, ['Bariaur Bounty Hunter']=1, ['Githzerai Sellsword']=1}},
  {170, 'Mercykillers', {['Mercykiller']=1, ['Mercykiller Mage']=1, ['Mercykiller Cleric']=1}},
}
local MAPS = {9501, 9502, 9503, 9505, 9506, 9507, 9509, 9510}
local HOLD, WATCH = 170, 180  -- ticks after landing: hostile by then; and how long to watch them
local n, i, step, t, bad, street, foes = 0, 0, 'next', 0, 0, nil, {}
-- A member who is panicked or held does not run what he is told, so the first one with nothing wrong does it.
local function able()
  for k = 0, 7 do
    local q = PSTF_PartyId(k)
    if q and q ~= -1 and PSTF_State(q) % 64 == 0 then return q end
  end
end
local function eval(s) PSTF_EvalAs(able() or PSTF_PartyId(0), s, 1) end
local function set(k, v) eval(string.format('SetGlobal("%s","GLOBAL",%d)', k, v)) end
local function note(s) PSTF_Note('ambush_groups: ' .. s) end
local function fail(s) bad = bad + 1 note('BAD: ' .. GROUPS[i][2] .. ': ' .. s) end
local function go(s) step, t = s, 0 end
local function others()
  local mine, out = {}, {}
  for k = 0, 7 do mine[PSTF_PartyId(k) or -1] = true end
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    if not mine[tonumber(id)] then out[#out + 1] = {id = tonumber(id), name = Infinity_FetchString(tonumber(ref)) or '?'} end
  end
  return out
end
function pstfTestTick()
  n = n + 1
  if n < 20 then return end
  if (step == 'force' or step == 'clean' or step == 'leave') and not able() then return end  -- wait until somebody is fit
  t = t + 1
  if n % 5 == 0 then for k = 0, 7 do local q = PSTF_PartyId(k) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end end
  local here = PSTF_AreaRes()
  if step == 'next' then
    street = street or here
    i = i + 1
    if not GROUPS[i] then
      PSTF_Note(bad == 0 and 'ambush_groups: ok' or 'TEST FAIL: ambush_groups: ' .. bad .. ' problems')
      pstfTestTick = nil
      return
    end
    go('force')
  elseif step == 'force' then
    if t == 1 then set('XQ_FORCEMAP', MAPS[(i - 1) % #MAPS + 1]) end
    if t == 6 then set('XQ_FORCE', GROUPS[i][1]) go('travel') end
  elseif step == 'travel' then
    if here == 'AR' .. MAPS[(i - 1) % #MAPS + 1] then go('land')
    elseif t > 500 then fail('no ambush, still in ' .. here) go('next')
    end
  elseif step == 'land' and t == HOLD then
    foes = others()
    local c = {}
    for _, f in ipairs(foes) do
      c[f.name] = (c[f.name] or 0) + 1
      if not GROUPS[i][3][f.name] then fail(f.name .. ' does not belong here') end
      f.x, f.y = PSTF_SpritePos(f.id, 1)
      f.casts = PSTF_Casts(f.id)
    end
    local s = {}
    for k, v in pairs(c) do s[#s + 1] = v .. ' ' .. k end
    note(GROUPS[i][2] .. ' in ' .. here .. ': ' .. table.concat(s, ', '))
    if #foes == 0 then fail('nobody came') end
    go('watch')
  elseif step == 'watch' then
    for _, f in ipairs(foes) do
      local _, _, _, ea = PSTF_Side(f.id, 1)
      if ea == 255 then f.hostile = true end
      local a, x, y = PSTF_Action(f.id, 1), PSTF_SpritePos(f.id, 1)
      if a == 3 or a == 134 or a == 105 or a == 31 or PSTF_Casts(f.id) > f.casts or (x and (x - f.x) ^ 2 + (y - f.y) ^ 2 > 400) then f.acted = true end
    end
    if t == WATCH then
      for _, f in ipairs(foes) do
        if not f.hostile then fail(f.name .. ' is not hostile') end
        if not f.acted and f.name ~= 'Cranium Rat' then fail(f.name .. ' does nothing (action ' .. tostring((PSTF_Action(f.id, 1))) .. ')') end
      end
      go('clean')
    end
  elseif step == 'clean' then
    if t % 40 == 1 then set('XQ_CLEAN', 1) end
    if t > 20 and #others() == 0 then go('leave')
    elseif t > 600 then fail('they do not go away') go('leave') end
  elseif step == 'leave' then
    if t == 1 then set('XQ_FLEE', 2) end  -- the area script takes everyone home, as after a click on an exit
    if t > 60 and here == street then go('next')
    elseif t > 400 then fail('not back in ' .. street .. ', in ' .. here) i = #GROUPS go('next') end
  end
end
