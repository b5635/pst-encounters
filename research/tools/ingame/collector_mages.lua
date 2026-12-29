-- Collector mages component (14), real time: the three level 2 Collector mages on their own scripts. They are neutral
-- and cast nothing before they turn hostile; then each uses its two memorised spells with a casting time, and once
-- they are spent fights with its knife. The party is held, so a hit point lost by a mage is its own doing.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\collector_mages.lua -Timeout 220
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'collector_mages: ok|TEST FAIL'
local WHO = {
  {'XQCMAG', -250, -75, 2},  -- two Magic Missiles
  {'XQCMG2', -250, 0, 2},    -- Chromatic Orb, Blindness
  {'XQCMG3', -250, 75, 2},   -- Armor, then Magic Missile
}
local n, tno, X, Y, before, bad = 0, nil, 0, 0, {}, ''
local phase, after = 0, 0
local function note(s) PSTF_Note('collector_mages: ' .. s) end
local function ids() local t = {} for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end return t end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
function pstfTestTick()
  n = n + 1
  if n == 2 then
    tno = PSTF_PartyId(0)
    X, Y = PSTF_SpritePos(tno, 1)
    PSTF_EvalAs(tno, 'SetGlobal("AR0109_Visited","GLOBAL",1)', 1)
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 then PSTF_EvalAs(q, 'ChangeAIScript("",0)', 1) end
    end
  end
  for i, w in ipairs(WHO) do
    if n == 5 + 4 * i then
      before = ids()
      PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', w[1], math.floor(X + w[2]), math.floor(Y + w[3])), 1)
    end
    if n == 8 + 4 * i then
      for k in pairs(ids()) do if not before[k] then w.id = k end end
      if not w.id then PSTF_Note('TEST FAIL: collector_mages: no ' .. w[1]) pstfTestTick = nil return end
      w.c0, w.acts, w.last, w.ticks, w.instant, w.done, w.early = PSTF_Casts(w.id), '', -1, 0, 0, 0, nil
      w.cls = PSTF_Class(w.id)
      PSTF_SetHp(w.id, 3000, 3000)
    end
  end
  if n < 30 then return end
  if n % 5 == 0 then
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 then
        local _, _, h = PSTF_SpritePos(q, 1)
        if h and h < 500 then PSTF_SetHp(q, 900, 900) end
      end
    end
    if phase < 2 then for _, w in ipairs(WHO) do if w.id then PSTF_SetHp(w.id, 3000, 3000) end end end
  end
  for i, w in ipairs(WHO) do
    if w.id then
      local a = PSTF_Action(w.id, 1)
      local c = PSTF_Casts(w.id) - w.c0
      if a == 31 then w.ticks = w.ticks + 1 end
      if c > w.done then
        if w.ticks < 6 then w.instant = w.instant + 1 end
        w.ticks = 0
      elseif a ~= 31 and w.ticks > 0 then
        w.ticks = 0
      end
      if c == 0 and (a == 3 or a == 134) and not w.early then w.early = n end
      w.done = c
      if a ~= w.last and #w.acts < 260 then w.acts = w.acts .. ' ' .. n .. ':' .. a w.last = a end
    end
  end
  if n == 90 then
    PSTF_Actors(500)
    for i, w in ipairs(WHO) do
      check(w.cls == 1, w[1] .. ' is not a mage (class ' .. tostring(w.cls) .. ')')
      check(w.done == 0, w[1] .. ' cast while neutral')
    end
    for i, w in ipairs(WHO) do PSTF_EvalAs(w.id, 'Enemy()', 1) end
    phase = 1
  end
  if phase == 1 and n > 90 then
    local all = true
    for _, w in ipairs(WHO) do if w.done < w[4] then all = false end end
    if all then
      PSTF_Actors(500)
      for i, w in ipairs(WHO) do
        note(string.format('%s casts %d in %d instant, actions%s', w[1], w.done, w.instant, w.acts))
        check(w.done == w[4], w[1] .. ' cast ' .. tostring(w.done) .. ' of ' .. w[4])
        check(w.instant == 0, w[1] .. ' had an instant cast')
        check(not w.early, w[1] .. ' fought by hand before its first spell')
      end
      phase, after = 2, n
    elseif n > 1500 then
      PSTF_Note('TEST FAIL: collector_mages: the mages did not use their spells')
      pstfTestTick = nil
      return
    end
  end
  if phase == 2 and n >= after + 300 then
    PSTF_Actors(900)
    local melee = 0
    for i, w in ipairs(WHO) do
      local a = PSTF_Action(w.id, 1)
      if a == 3 or a == 134 then melee = melee + 1 end
      note(string.format('%s after its spells: action %s', w[1], tostring(a)))
    end
    check(melee > 0, 'none of the mages fought by hand once its spells were spent')
    PSTF_Note(bad == '' and 'collector_mages: ok' or 'TEST FAIL: collector_mages:' .. bad)
    pstfTestTick = nil
  end
end
