-- One real ambush for the "new enemies" Short. record_enemies.ps1 puts PST:EE Forever's bg3_lib.lua (the step queue H)
-- and `CLIP = {id=, force=, map=, night=, zoom=, secs=}` in front. The party stands in the save's own street; XQ_FORCE and
-- XQ_FORCEMAP (modgen.py) ask the mod for one ambush by that group on that map, and the mod does the rest. Nobody's HP,
-- level or gear is touched and no creature is placed by hand. Turn-based, the party plays itself.
-- Env PSTF_TEST_TICK=1, PSTF_TBC_AUTOPARTY=1.
H.id = 'enemies'
H.partyFloor, H.foeFloor = nil, nil  -- bg3_lib keeps the party alive by default: off
local tno, home, last, fought = nil, nil, '', 0
local function names()
  local t = {}
  for i in PSTF_ActorRefs():gmatch('(%-?%d+),%-?%d+;') do
    local id = tonumber(i)
    local x, _, hp, _, ref = PSTF_SpritePos(id, 1)
    if x and x >= 0 and hp and hp > 0 and not H.isParty(id) and ref and ref > 0 then t[#t + 1] = Infinity_FetchString(ref) .. ' hp' .. hp end
  end
  table.sort(t)
  return table.concat(t, ', ')
end
local function nameOf(id)
  if H.isParty(id) then return 'party ' .. H.nameOf(id) end
  local _, _, _, _, ref = PSTF_SpritePos(id, 1)
  return ref and Infinity_FetchString(ref) or '?'
end
H.ticks[#H.ticks + 1] = function()
  local id, round = H.cur()
  if not id or id == -1 then return end
  local k = id .. ':' .. round
  if k ~= last then last = k fought = fought + 1 H.note(('turn r%d %s'):format(round, nameOf(id))) end
end
H.run(function()
  H.waitMs(CLIP.wait or 11000)  -- launch overlays
  H.step(function()
    tno, home = PSTF_PartyId(0), PSTF_AreaRes()
    if CLIP.night then C:Eval('DayNight(0)') end
    PSTF_Zoom(PSTF_Zoom() * (CLIP.zoom or 0.6))
    local x, y = PSTF_SpritePos(tno, 1)
    PSTF_CenterAt(x, y)
    H.note(('title street %s, party %s'):format(home, PSTF_PartyNames()))
    for i = 0, 5 do
      local p = PSTF_PartyId(i)
      if p and p ~= -1 then H.note(('party %d hp %d'):format(i, H.hp(p))) PSTF_EvalAs(p, ('MoveToPoint([%d.%d])'):format(x + 120 - i * 35, y + 50 + i % 2 * 30)) end
    end
  end)
  H.waitMs(2600)
  H.step(function()
    C:Eval(('SetGlobal("XQ_FORCEMAP","GLOBAL",%d)'):format(CLIP.map))
    C:Eval(('SetGlobal("XQ_FORCE","GLOBAL",%d)'):format(CLIP.force))
  end)
  H.waitUntil(function() return PSTF_AreaRes() ~= home end, 15000)
  H.step(function()
    if PSTF_AreaRes() == home then return H.fail('no ambush') end
    H.note('landed in ' .. PSTF_AreaRes())
  end)
  H.waitUntil(function() return names() ~= '' end, 8000)
  H.step(function()
    if names() == '' then return H.fail('no enemies') end
    H.note('title fight: ' .. names())
    for i = 0, 5 do local p = PSTF_PartyId(i) if p and p ~= -1 then H.note(('party %d hp %d'):format(i, H.hp(p))) end end
  end)
  H.waitUntil(function() return H.cur() ~= -1 end, 20000)
  H.step(function()
    if H.cur() == -1 then return H.fail('no fight') end
    local t = H.now()
    H.waitUntil(function() return H.cur() == -1 or H.now() - t > (CLIP.secs or 50) * 1000 end, 120000)
  end)
  H.step(function() H.note(('title over after %d turns, left: %s'):format(fought, names())) end)
  H.waitMs(1500)
end)
