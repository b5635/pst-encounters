-- The optional Mausoleum component, played through: AR0200 -> AR0208 -> AR0209 -> Strahan dies -> AR0208 again.
-- Needs PST:EE Forever ([dev] lua=1) and component 10. From D:\pst-ee-forever, real time:
--   tools\itest.ps1 -Save 000700026 -Lua D:\pst-encounters\research\tools\ingame\mausoleum.lua -Timeout 330
--     -Env @{PSTF_DLG_TEST='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'mausoleum: ok|TEST FAIL'
-- (save 026 stands before the Mausoleum and has never been inside; launch.ps1 and the travel write Baldur.lua and the auto-save)
-- 1. Every creature of both areas is there, once, with the right body and near its spot, and the round of spawns ends (0208_Respawn 0).
-- 2. Group by group: the party (no scripts, cannot die) stands before it; only that group may come, and its casters cast.
-- 3. The trap at 4040, 2502 brings its four skeletons.
-- 4. The sanctum waits while Strahan talks, then fights. When he dies all the undead fall, Spirit_Quest is 3, the spirit appears.
local ANIM = {S = 0xEB00, G = 0xEB10, F = 0xEB20}
local W, B = 'worker', 'giant'  -- the game's own
local ROOMS = {  -- where the party stands, then name of the group, then {body, x, y}; the same numbers as modgen.TOMB
  {1640, 1560, 'crypt 8', {{W, 1745, 1480}, {W, 1860, 1450}}},
  {3640, 760, 'crypts 1 to 3', {{'S', 3668, 549}, {'S', 3569, 688}, {'S', 3762, 698}, {W, 3640, 620}}},
  {420, 2090, 'crypt 7', {{'S', 213, 2205, 'XQTMAG', 4}, {'S', 345, 1955}, {'S', 330, 2137}, {'S', 495, 2042}}},
  {2560, 2150, 'crypt 12', {{'G', 2668, 2164}, {'S', 2454, 2106}, {'S', 2336, 2076}, {'G', 2730, 2121}}},
  {3180, 1200, 'crypt 9', {{'ghast', 3091, 1112}, {'S', 3271, 1169}}},
  {2060, 3010, 'crypts 5 and 6', {{'G', 1927, 3008, 'XQTPRI', 4}, {'G', 2102, 3126}, {'G', 2242, 2993}, {'S', 1958, 3114}, {'S', 2030, 3050}}},
  {620, 3080, "Strahan's door", {{'F013', 540, 3080, 'XQTNEC', 9}, {'G', 700, 3010}, {'G', 690, 3100}}},
}
local SANCTUM = {{'F', 968, 763}, {'G', 823, 906}, {'G', 670, 779, 'XQTPRI', 4}, {'F', 535, 665}}
local COUNT = {AR0208 = 32, AR0209 = 7}  -- 31 undead and the necromancer; 6 and Strahan
local LOOK = 9000  -- ms before a group
local woke = {}
local ONLY = QUICK and 7  -- a copy of this file with QUICK = true as its first line starts at Strahan's door
-- Turn-based: a copy with TURNS = true as its first line, PSTF_TBC_AUTOPARTY='1' in place of PSTF_TBC_NOFIGHT, -Timeout 600. Only the
-- three caster rooms, the ghast (the log says who is paralyzed) and the sanctum; the casters get 3000 HP so that they live to use every spell; every turn is in combat.log.
local SKIP = TURNS and {[1] = true, [2] = true, [4] = true} or {}
if TURNS then LOOK = 75000 end
local bad, room, seen, reg, from, retried, strahan = {}, 0, {}, nil, nil, false, nil
local function note(s) PSTF_Note('mausoleum: ' .. s) end
local function wrong(s) bad[#bad + 1] = s note('WRONG: ' .. s) end
local function now() return Infinity_GetClockTicks() end
local phase, t, last = 'start', now(), 0
local function go(p) phase, t, last = p, now(), p:find('to 02') and -12000 or 0 note('-> ' .. p) end
local function party(f) for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then f(q, i) end end end
local function mine(id) local m = false party(function(q) m = m or q == id end) return m end
local function global(name, v, scope) return PSTF_Trigger(PSTF_PartyId(0), 0x400F, v, '', (scope or 'GLOBAL') .. name, 1) == 1 end
local function others()
  local out = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do
    id = tonumber(id)
    if not mine(id) then
      local x, y, h = PSTF_SpritePos(id, 1)
      out[#out + 1] = {id = id, x = x, y = y, h = h, anim = PSTF_AnimId(id, 1) % 0x10000}
    end
  end
  return out
end
local function body(a)
  for k, v in pairs(ANIM) do if v == a then return k end end
  return a == 0xF01A and 'ghast' or string.format('%X', a)
end
local function nearest(list, x, y, b)  -- b: only this body
  local best, d
  for _, c in ipairs(list) do
    local q = math.sqrt((c.x - x) ^ 2 + (c.y - y) ^ 2)
    if not c.taken and (not b or body(c.anim) == b) and (not d or q < d) then best, d = c, q end
  end
  return best, d
end
local function find(list, want, where)  -- in the sanctum everybody has moved by the time the talk is over: by body, not by place
  for _, w in ipairs(want) do
    local c, d = nearest(list, w[2], w[3], want == SANCTUM and w[1] or nil)
    if not c or want ~= SANCTUM and d > (w[1] == W and 250 or 90) then  -- the workers walk about wrong(string.format('%s: nobody at %d,%d (nearest %.0f px away)', where, w[2], w[3], d or -1))
    else
      c.taken, w.id, w.casts = true, c.id, PSTF_Casts(c.id)
      local b = body(c.anim)
      if w[1] ~= W and w[1] ~= B and b ~= w[1] then wrong(string.format('%s: %s at %d,%d, wanted %s', where, b, w[2], w[3], w[1])) end
    end
  end
end
local function safe()
  party(function(q)
    local _, _, h = PSTF_SpritePos(q, 1)
    if h and h < 500 then PSTF_SetHp(q, 900, 900) end
  end)
end
local spot, jumped, since = nil, 0, 0
local function stand(x, y) spot, jumped, since = {x, y}, 0, now() PSTF_CenterAt(x, y) end
local function jump()  -- until everybody is there: whoever is held (the ghast!) cannot jump
  if not spot or now() - jumped < 700 then return end
  jumped = now()
  local all = true
  party(function(q, i)
    local x, y = PSTF_SpritePos(q, 1)
    if math.abs(x - spot[1]) + math.abs(y - spot[2]) > 260 then all = false PSTF_EvalAs(q, ('JumpToPoint([%d.%d])'):format(spot[1] + 25 * i, spot[2]), 1) end
  end)
  if all then spot = nil end
end
local function region(name)
  for id, _, n, x, y in string.gmatch(PSTF_Regions(), '(%-?%d+):(%a+):%-?%d+:%-?%d+:([^:]*):[^:]*:(%-?%d+),(%-?%d+);') do
    if n:lower() == name then return {id = tonumber(id), x = tonumber(x), y = tonumber(y)} end
  end
end
local DOOR = {to0209 = {514, 3004}, to0208 = {951, 528}}  -- the entrances beside them (fr0209 in AR0208, fr0208 in AR0209)
local function travel(name)
  reg, from, retried = region(name), PSTF_AreaRes(), false
  if not reg then wrong('no travel region ' .. name .. ' in ' .. from) return end
  local d = from ~= 'AR0200' and DOOR[name] or {reg.x + 40, reg.y + 60}
  stand(d[1], d[2])
end
local function acts(id) local a = PSTF_Action(id, 1) return a == 3 or a == 134 or a == 31 or a == 105 end
local function sanctum_early()
  if strahan and phase == 'talk' and not global('0209_Attack', 1, 'AR0209') then
    for _, w in ipairs(SANCTUM) do if w.id and acts(w.id) and not w.early then w.early = true wrong(w[1] .. ' fights before Strahan is done talking') end end
  end
end
local function finish()
  if TURNS then PSTF_CombatMode(0) end
  PSTF_Note((#bad == 0 and 'mausoleum: ok' or 'TEST FAIL: mausoleum: ' .. table.concat(bad, '; ')))
  pstfDlgTest = nil
end
local function step(ms)
  if phase == 'start' then
    if ms > 2500 then party(function(q) PSTF_EvalAs(q, 'ChangeAIScript("",0)', 1) end) travel('to0208') go('to 0208') end
  elseif phase == 'to 0208' or phase == 'to 0209' or phase == 'back to 0208' then
    if PSTF_AreaRes() ~= from then return go(phase == 'to 0208' and 'crypts' or phase == 'to 0209' and 'talk' or 'after') end
    if ms > 1500 and not spot and ms - last > 6000 then  -- a click, as a player does; every other try walks all of them in (the exits want the whole party)
      last, retried = ms, not retried
      if retried then PSTF_ClickObject(reg.id, reg.x, reg.y) else party(function(q) PSTF_RegionEnter(q, reg.id) end) end
    end
    if ms > 45000 then wrong('no travel from ' .. from) return finish() end
  elseif phase == 'crypts' then
    if ms < 5000 then return end
    local list = others()
    note(#list .. ' creatures in AR0208') PSTF_Actors(0)
    if #list ~= COUNT.AR0208 + 1 and #list ~= COUNT.AR0208 then wrong(#list .. ' creatures in AR0208, wanted ' .. COUNT.AR0208 .. ' and maybe the spirit') end
    for _, r in ipairs(ROOMS) do find(list, r[4], r[3]) end
    if TURNS then
      for _, r in ipairs(ROOMS) do for _, w in ipairs(r[4]) do if w[4] and w.id then PSTF_SetHp(w.id, 3000, 3000) end end end
      PSTF_CombatMode(1)
    end
    if ONLY then room = ONLY - 1 for i = 1, room do for _, w in ipairs(ROOMS[i][4]) do w.dead = true end end end
    if not global('0208_Respawn', 0) then wrong('0208_Respawn is still 1') end
    go('room')
  elseif phase == 'room' then
    local r = ROOMS[room]
    if ONLY and room < ONLY then r = nil end
    local done = TURNS and r  -- every caster of the room has used up its spells
    if done then for _, w in ipairs(r[4]) do if w[4] and w.id and PSTF_Casts(w.id) - w.casts < w[5] then done = false end end end
    if r and ms < LOOK and not (done and ms > 20000) then
      for _, w in ipairs(r[4]) do if w.id and acts(w.id) then w.woke = true end end
      return
    end
    if r then
      local mineOf, n, casts = {}, 0, ''
      for _, w in ipairs(r[4]) do
        if w.id then mineOf[w.id] = true if w.woke then n = n + 1 end end
        if w[4] and w.id then
          local k = PSTF_Casts(w.id) - w.casts
          casts = casts .. ', ' .. w[4] .. ' cast ' .. k
          if k == 0 then wrong(r[3] .. ': ' .. w[4] .. ' cast nothing') end
          if k > w[5] then wrong(r[3] .. ': ' .. w[4] .. ' cast more than it knows') end
        end
      end
      local came = 0
      for _, o in ipairs(ROOMS) do if o ~= r then for _, w in ipairs(o[4]) do if w.id and not w.dead and acts(w.id) then came = came + 1 end end end end
      note(string.format('%s: %d of %d fight%s; %d from other rooms', r[3], n, #r[4], casts, came))
      if n == 0 then wrong(r[3] .. ': nobody fights') end
      if came > 0 then wrong(r[3] .. ': ' .. came .. ' came along from other rooms') end
      local x, y = r[1], r[2]
      for _, c in ipairs(others()) do if (c.x - x) ^ 2 + (c.y - y) ^ 2 < 450 ^ 2 then PSTF_EvalAs(c.id, 'Kill(Myself)', 1) end end
      for _, w in ipairs(r[4]) do w.dead = true end
    end
    repeat room = room + 1 until not SKIP[room]
    if TURNS and not ROOMS[room] then  -- nobody leaves in the middle of a fight: end it first
      PSTF_CombatMode(0)
      for _, c in ipairs(others()) do if c.anim ~= 0xF014 then PSTF_EvalAs(c.id, 'Kill(Myself)', 1) end end
      travel('to0209') return go('to 0209') end
    if not ROOMS[room] then
      seen = {} for _, c in ipairs(others()) do seen[c.id] = true end
      stand(4040, 2495) return go('trap')
    end
    stand(ROOMS[room][1], ROOMS[room][2]) go('room')
  elseif phase == 'trap' then
    local new = {}
    for _, c in ipairs(others()) do if not seen[c.id] then new[#new + 1] = c.id end end
    if ms - last > 3000 or ms < last then
      last = ms
      local x, y = PSTF_SpritePos(PSTF_PartyId(0), 1)
      local status = '?'
      for v = 0, 15 do if global('0208_Status', v, 'AR0208') then status = v end end
      note(string.format('trap at %d ms: leader at %.0f,%.0f, status %s (odd: set off), waiting to spawn %s, %d new', ms, x, y,
        status, tostring(global('0208_Trap_Spawn', 1)), #new))
    end
    if ms < 3000 or #new < 4 and ms < 30000 then return end  -- the game looks at this spawn group now and then only
    local n = #new
    for _, id in ipairs(new) do PSTF_EvalAs(id, 'Kill(Myself)', 1) end
    if spot then local x, y = PSTF_SpritePos(PSTF_PartyId(0), 1) wrong(string.format('the party did not get to the trap: it is at %.0f,%.0f', x, y)) end
    note('trap: ' .. n .. ' skeletons')
    if n ~= 4 then wrong('the trap brought ' .. n .. ' skeletons, not 4') end
    travel('to0209') go('to 0209')
  elseif phase == 'talk' then
    if ms < 3000 then return end
    if not strahan then
      strahan = PSTF_FindActor('Strahan')
      local list = others()
      note(#list .. ' creatures in AR0209, Strahan ' .. strahan) PSTF_Actors(0)
      if #list ~= COUNT.AR0209 then wrong(#list .. ' creatures in AR0209, wanted ' .. COUNT.AR0209) end
      find(list, SANCTUM, 'sanctum')
      if TURNS then for _, w in ipairs(SANCTUM) do if w.id then PSTF_SetHp(w.id, 3000, 3000) end end end
    end
    sanctum_early()
    if global('0209_Attack', 1, 'AR0209') and PSTF_Cutscene() ~= 1 then if TURNS then PSTF_CombatMode(1) end return go('fight') end
    if ms > 60000 then wrong('Strahan never attacks') return finish() end
  elseif phase == 'fight' then
    for _, c in ipairs(others()) do if c.anim >= 0xEB00 and c.anim <= 0xEB20 and acts(c.id) then woke[c.id] = true end end
    if ms - last > 3000 then last = ms PSTF_Actors(0) end
    if ms < (TURNS and (QUICK and 25000 or 60000) or 14000) then return end
    local n = 0
    for _, w in ipairs(SANCTUM) do
      if w[4] and w.id then
        local k = PSTF_Casts(w.id) - w.casts
        note('sanctum: ' .. w[4] .. ' cast ' .. k)
        if k == 0 then wrong('sanctum: ' .. w[4] .. ' cast nothing') end
      end
    end
    for _ in pairs(woke) do n = n + 1 end
    note('sanctum: ' .. n .. ' of 4 fight')
    if n < 4 then wrong('sanctum: only ' .. n .. ' of 4 fight') end
    -- turn-based: killed by an effect (op 13), in the running fight; an order would wait for his turn
    if TURNS then PSTF_StatusFxApply(strahan, 13, 0, 4, 1) else PSTF_EvalAs(strahan, 'Kill(Myself)', 1) end
    go('strahan dead')
  elseif phase == 'strahan dead' then
    if ms < 7000 or TURNS and #others() > 0 and ms < 90000 then return end  -- each falls on its own turn
    local n = #others()
    note(n .. ' left in the sanctum')
    if n > 0 then wrong(n .. ' still stand after Strahan') PSTF_Actors(0) end
    if not global('Spirit_Quest', 3) then wrong('Spirit_Quest is not 3') end
    travel('to0208') go('back to 0208')
  elseif phase == 'after' then
    if ms < 6000 then return end
    local list = others()
    note(#list .. ' left in AR0208') PSTF_Actors(0)
    -- he speaks to the party at once, says his thanks (Spirit_Quest 4) and goes
    if PSTF_FindActor('GSpirit') == -1 and not global('Spirit_Quest', 4) then wrong('the Guardian Spirit was not there') end
    note('Spirit_Quest 4: ' .. tostring(global('Spirit_Quest', 4)))
    if #list > 2 then wrong(#list .. ' still stand in AR0208') end
    finish()
  end
end
local calls, clicked = 0, 0
local function talk()  -- the spirit's and Strahan's dialogues: always the last reply; the phase's clock starts again after it
  if PSTF_InDialog() ~= 1 then return false end
  sanctum_early()
  if now() - clicked > 400 then
    clicked = now()
    local mark
    if dialogTable then for _, v in ipairs(dialogTable) do if v.marker ~= nil and not v.pstfRoll then mark = v.marker end end end
    if mark then pcall(worldScreen.OnDialogReplyClick, worldScreen, mark) else pcall(worldScreen.StepDialog, worldScreen) end
  end
  t = now()
  return true
end
function pstfDlgTest()
  calls = calls + 1
  if calls % 5 == 0 then safe() end
  if talk() then return end
  jump()
  if spot and (phase == 'room' or phase == 'trap') and now() - since < 30000 then t = now() end  -- the clock runs from their arrival
  local ok, err = pcall(step, now() - t)
  if not ok then PSTF_Note('TEST FAIL: mausoleum: lua error: ' .. tostring(err)) pstfDlgTest = nil end
end
