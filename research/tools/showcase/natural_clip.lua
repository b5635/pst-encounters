-- Real fights for the Mausoleum and Hive caster Shorts. record_natural.ps1 puts PST:EE Forever's bg3_lib.lua (the step queue H)
-- and a CLIP table in front. The fights play naturally (owner's rule, research/howto/testing.md): nobody's hit points, level or
-- stats are touched. Before a fight the party may rest and get items; from the first turn on it plays itself.
-- CLIP = {id=, zoom=, rest=bool, give={[slot]={'ITEM',..}}, stops={{name=, x=, y=, gx=, gy=}}, door='to0209'}
-- CLIP.hive = {priests=1, wizards=1, least=2, most=6, first=0, areas='AR0100 AR0200'}: finds a group of respawned Hive Thugs with that many casters, stands some
-- way off, and they turn hostile and come.
-- CLIP.before = {{member, 'order', ms}}: casts and items before the fight. CLIP.back = true: the Nameless One stays behind the others.
-- CLIP.go = {'AR0209', x, y}: goes to another area first; whoever talks there gets the last reply each time.
H.id = 'natural'
H.partyFloor, H.foeFloor = nil, nil  -- bg3_lib keeps the party alive by default: off
local last, turns = '', 0
local function inFight() local c = H.cur() return c and c ~= -1 end
local function party(f) for i = 0, 5 do local p = PSTF_PartyId(i) if p and p ~= -1 then f(p, i) end end end
local function nameOf(id)
  if H.isParty(id) then return 'party ' .. H.nameOf(id) end
  local _, _, _, _, ref = PSTF_SpritePos(id, 1)
  return ref and Infinity_FetchString(ref) or '?'
end
local function hps() local t = {} party(function(p, i) t[#t + 1] = i .. '=' .. H.hp(p) end) return table.concat(t, ' ') end
local function foes()
  local t = {}
  for i in PSTF_ActorRefs():gmatch('(%-?%d+),%-?%d+;') do
    local id = tonumber(i)
    local x, y, hp = PSTF_SpritePos(id, 1)
    if x and x >= 0 and hp and hp > 0 and not H.isParty(id) then t[#t + 1] = ('%s hp%d @%d,%d'):format(nameOf(id), hp, x, y) end
  end
  table.sort(t)
  return t
end
H.ticks[#H.ticks + 1] = function()
  local id, round = H.cur()
  if not id or id == -1 then return end
  local k = id .. ':' .. round
  if k ~= last then last = k turns = turns + 1 H.note(('turn r%d %s | %s'):format(round, nameOf(id), hps())) end
end
local function outside(what) if inFight() then H.fail(what .. ' in a fight: against the rule') return false end return true end
local function jump(x, y)
  party(function(p, i) PSTF_EvalAs(p, ('JumpToPoint([%d.%d])'):format(x + (i % 2) * 34 - 17, y + math.floor(i / 2) * 30), 1) end)
  PSTF_CenterAt(x, y)
end
local function fightOut(name)
  H.waitUntil(inFight, 15000)
  H.step(function()
    if not inFight() then return H.note('no fight at ' .. name) end
    H.note('title fight ' .. name .. ' | ' .. hps())
    H.waitUntil(function() return not inFight() end, (CLIP.secs or 240) * 1000)
    H.step(function() H.note(('title over %s after %d turns | %s'):format(name, turns, hps())) turns = 0 end)
    H.waitMs(CLIP.after or 2500)
  end)
end
local clicked = 0
function pstfDlgTest()
  if PSTF_InDialog() ~= 1 or Infinity_GetClockTicks() - clicked < 500 then return end
  clicked = Infinity_GetClockTicks()
  local mark
  for _, v in ipairs(dialogTable or {}) do if v.marker ~= nil and not v.pstfRoll then mark = v.marker end end
  if mark then pcall(worldScreen.OnDialogReplyClick, worldScreen, mark) else pcall(worldScreen.StepDialog, worldScreen) end
end
H.run(function()
  H.waitMs(CLIP.wait or 11000)  -- launch overlays
  H.step(function()
    H.note('start ' .. PSTF_AreaRes() .. ' | ' .. hps())
    if CLIP.list then for _, f in ipairs(foes()) do H.note('there: ' .. f) end end
    if CLIP.rest and outside('rest') then party(function(p, i) if i == 0 then PSTF_EvalAs(p, 'RestPartyEx(0,0,TRUE)', 1) end end) end
  end)
  if CLIP.rest then H.waitMs(6000) end
  H.step(function()
    if CLIP.give and outside('items') then
      party(function(p, i)
        -- No Swarm Curse in the videos, so nobody carries the Fly Charm that casts it (owner, 2026-12-27).
        for _ = 1, 3 do PSTF_EvalAs(p, 'DestroyItem("CFLYCHRM")', 0) end
        for slot, item in pairs(CLIP.give[i] or {}) do
          PSTF_EvalAs(p, ('GiveItemCreate("%s",Myself,%d,0,0)'):format(item[1], item[2] or 1), 0)
          PSTF_EvalAs(p, ('XEquipItem("%s",Myself,%d,TRUE)'):format(item[1], slot), 0)
        end
      end)
    end
  end)
  H.waitMs(2500)
  H.step(function() H.note('ready | ' .. hps()) PSTF_Zoom(PSTF_Zoom() * (CLIP.zoom or 0.6)) end)
  for _, b in ipairs(CLIP.before or {}) do  -- {member, 'order'}: what a player casts before opening the door
    H.step(function() if outside('buffs') then PSTF_EvalAs(PSTF_PartyId(b[1]), b[2], 1) end end)
    H.waitMs(b[3] or 4500)
  end
  if CLIP.go then
    H.step(function() if outside('travel') then PSTF_EvalAs(PSTF_PartyId(0), ('TeleportParty("%s",[%d.%d],0)'):format(CLIP.go[1], CLIP.go[2], CLIP.go[3]), 1) end end)
    H.waitUntil(function() return PSTF_AreaRes() == CLIP.go[1] end, 30000)
    if CLIP.back then H.step(function() PSTF_EvalAs(PSTF_PartyId(0), ('JumpToPoint([%d.%d])'):format(CLIP.back[1], CLIP.back[2]), 1) end) end
    H.waitMs(1500)
    H.step(function() H.note('arrived | ' .. hps()) for _, f in ipairs(foes()) do H.note('there: ' .. f) end end)
    H.waitUntil(inFight, 60000)
    fightOut(CLIP.id)
  end
  if CLIP.hive then
    -- The Hive areas in turn, their thugs due to respawn (the game's own variables), until a group has the casters the clip wants.
    -- Thugs that stood there before are sent away, nobody has met them yet, so that the next visit deals new ones.
    local A = {{'AR0100', 1500, 1300, '0100_Respawn'}, {'AR0200', 1500, 1500, 'Respawn_0200'},
               {'AR0300', 1500, 1900, 'Respawn_0300'}, {'AR0400', 2072, 1879, 'Respawn_0400'}}
    local h, visit, gang = CLIP.hive, 0, {}
    if h.areas then for i = #A, 1, -1 do if not h.areas:find(A[i][1]) then table.remove(A, i) end end end
    -- Where the party stands from the group, so that no roof hides it: {area, x, y of the group, dx, dy}, dx nil = a bad spot.
    local spots = {{'AR0300', 1031, 2641}, {'AR0400', 3527, 1516}, {'AR0300', 2767, 725}, {'AR0200', 2237, 2674}, {'AR0300', 881, 1958, -120, 170}}
    local function spot(b)
      for _, p in ipairs(spots) do
        if p[1] == PSTF_AreaRes() and (p[2] - b.x) ^ 2 + (p[3] - b.y) ^ 2 < 250 ^ 2 then return p end
      end
      return {0, 0, 0, h.dx or -300, h.dy or 120}
    end
    local tno = PSTF_PartyId(0)
    local function look()
      local t, wild = {}, {}
      for i in PSTF_ActorRefs():gmatch('(%-?%d+),%-?%d+;') do
        local id = tonumber(i)
        local n = nameOf(id)
        local x, y, hp = PSTF_SpritePos(id, 1)
        if hp and hp > 0 and not H.isParty(id) then
          if n == 'Hive Priest' or n == 'Hive Wizard' or n == 'Hive Thug' then t[#t + 1] = {id = id, n = n, x = x, y = y}
          elseif n:find('Abishai') then wild[#wild + 1] = {x = x, y = y} end
        end
      end
      local best
      for _, a in ipairs(t) do
        local c = {Priest = 0, Wizard = 0, Thug = 0}
        for _, b in ipairs(t) do
          if (a.x - b.x) ^ 2 + (a.y - b.y) ^ 2 < 380 ^ 2 then local k = b.n:sub(6) c[k] = c[k] + 1 end
        end
        a.score = 3 * (c.Priest + c.Wizard) + c.Thug + ((c.Priest > 0 and c.Wizard > 0) and 3 or 0)
        a.c = c
        local far = true
        for _, w in ipairs(wild) do if (a.x - w.x) ^ 2 + (a.y - w.y) ^ 2 < 1000 ^ 2 then far = false end end
        if far and spot(a)[4] and c.Priest >= (h.priests or 1) and c.Wizard >= (h.wizards or 1) and c.Priest + c.Wizard + c.Thug <= (h.most or 6) and c.Priest + c.Wizard + c.Thug >= (h.least or 2)
          and (not best or a.score > best.score) then best = a end
      end
      return best, t
    end
    local function go()
      visit = visit + 1
      if visit > 100 then return H.fail('no such group in 100 visits') end
      local a = A[(visit + (h.first or 0)) % #A + 1]
      if a[1] == PSTF_AreaRes() then return go() end
      if not outside('travel') then return end
      PSTF_EvalAs(tno, ('SetGlobal("%s","GLOBAL",1)'):format(a[4]), 1)
      H.waitMs(250)
      H.step(function() PSTF_EvalAs(tno, 'SetGlobal("AR0109_Visited","GLOBAL",1)', 1) end)
      H.waitMs(250)
      H.step(function() PSTF_EvalAs(tno, ('TeleportParty("%s",[%d.%d],0)'):format(a[1], a[2], a[3]), 1) end)
      H.waitUntil(function() return PSTF_AreaRes() == a[1] end, 20000)
      H.waitMs(1500)
      H.step(function()
        local best, all = look()
        if visit > 4 and best then
          H.note(('group in %s @%d,%d: %d priests, %d wizards, %d thugs'):format(a[1], best.x, best.y, best.c.Priest, best.c.Wizard, best.c.Thug))
          for _, w in ipairs(all) do if (w.x - best.x) ^ 2 + (w.y - best.y) ^ 2 < 380 ^ 2 then gang[#gang + 1] = w.id end end
          return jump(math.floor(best.x + spot(best)[4]), math.floor(best.y + spot(best)[5]))
        end
        for _, w in ipairs(all) do PSTF_EvalAs(w.id, 'DestroySelf()', 1) end
        H.waitMs(400)
        H.step(go)
      end)
    end
    H.step(go)
    H.waitMs(1200)
    -- They come for the party, all of them at once: jumping on people who stand about would be unfair (owner, 2026-12-27).
    H.step(function() H.note('title walk hive') for _, id in ipairs(gang) do PSTF_EvalAs(id, 'Enemy()', 1) end end)
    fightOut('hive')
  end
  for _, s in ipairs(CLIP.stops or {}) do
    H.step(function() if outside('jump') then jump(s.x, s.y) end end)
    H.waitMs(1200)
    if s.gx then
      H.step(function() H.note('title walk ' .. s.name) if not inFight() then party(function(p, i) PSTF_EvalAs(p, ('MoveToPoint([%d.%d])'):format(s.gx + (i % 2) * 34 - 17, s.gy + math.floor(i / 2) * 30), 1) end) end end)
    end
    fightOut(s.name)
  end
  H.step(function() H.note('left: ' .. table.concat(foes(), '; ')) end)
  H.waitMs(800)
end)
