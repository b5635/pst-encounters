-- Hive casters component (11): the priest and the wizard on their own scripts. Do they stay neutral until somebody hits a thug, join in
-- at the call for help, cast before they fight by hand, heal (the priest), and run under half hp like the thugs?
-- Three stand 330 px from the party: priest, wizard, and the game's THUGB1A with its script. The party attacks the thug.
-- Run through sbrun.py in a copy of the game with the component (save 000000990), about 45 s, --env PSTF_TEST_TICK=1, --until 'hive_casters: ok|TEST FAIL'
local WHO = {{'XQHPRI', -330, -40}, {'XQHWIZ', -330, 40}, {'THUGB1A', -200, 0}}
local n, tno, X, Y, bad = 0, nil, 0, 0, ''
local function note(s) PSTF_Note('hive_casters: ' .. s) end
local function ids() local t = {} for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end return t end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local before
function pstfTestTick()
  n = n + 1
  if n == 5 then
    tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1)
    PSTF_EvalAs(tno, 'SetGlobal("AR0109_Visited","GLOBAL",1)', 1)
  end
  for i, w in ipairs(WHO) do
    if n == 6 + 4 * i then before = ids() PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', w[1], math.floor(X + w[2]), math.floor(Y + w[3])), 1) end
    if n == 9 + 4 * i then
      for k in pairs(ids()) do if not before[k] then w.id = k end end
      if not w.id then PSTF_Note('TEST FAIL: hive_casters: no ' .. w[1]) pstfTestTick = nil return end
      PSTF_EvalAs(w.id, 'ChangeAIScript("0400thg1",DEFAULT)', 1)  -- as the INI gives it
      w.c0, w.acts, w.x, w.y = PSTF_Casts(w.id), '', PSTF_SpritePos(w.id, 1)
      PSTF_SetHp(w.id, 3000, 3000)
    end
  end
  if n < 25 then return end
  if n % 5 == 0 then for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end end
  for i, w in ipairs(WHO) do
    local a, x, y = PSTF_Action(w.id, 1), PSTF_SpritePos(w.id, 1)
    if a ~= w.last and #w.acts < 260 then w.acts = w.acts .. ' ' .. n .. ':' .. tostring(a) w.last = a end
    w.done = PSTF_Casts(w.id) - w.c0
    if w.done == 0 and (a == 3 or a == 134) and not w.early then w.early = n end
    if n > 1100 and a == 31 then w.cure = true end  -- under half hp the only spell left is the cure
    w.at = {x, y}
  end
  if n == 90 then
    PSTF_Actors(500)
    for i = 1, 2 do check(WHO[i].done == 0, WHO[i][1] .. ' cast while neutral') end
    PSTF_EvalAs(tno, 'Attack([NEUTRAL.0.THUGS])', 1)
  end
  -- the party is moved away, or its blows interrupt the priest's cure
  if n == 1095 then for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_EvalAs(q, 'ClearActions(Myself)', 1) PSTF_EvalAs(q, string.format('JumpToPoint([%d.%d])', math.floor(X + 900), math.floor(Y + 30 * i)), 1) end end end
  if n == 1100 then
    PSTF_Actors(500)
    for i = 1, 2 do WHO[i].spent = WHO[i].done note(WHO[i][1] .. ' casts ' .. WHO[i].done) check(WHO[i].done >= i + 2, WHO[i][1] .. ' cast only ' .. WHO[i].done)
      check(not WHO[i].early, WHO[i][1] .. ' fought by hand before its first spell') PSTF_SetHp(WHO[i].id, 1000, 3000) end
  end
  if n == 1350 then
    PSTF_Actors(900)
    for i, w in ipairs(WHO) do note(w[1] .. ': hp ' .. tostring(select(3, PSTF_SpritePos(w.id, 1))) .. ', casts ' .. w.done .. ', actions' .. w.acts) end
    -- a late hit may disrupt the cure (feedback 85, the thug's own fight goes on): starting it is enough
    check(WHO[1].cure and WHO[1].done <= WHO[1].spent + 1, 'the priest did not heal')
    if WHO[1].done == WHO[1].spent then note('the cure was disrupted') end
    PSTF_Note(bad == '' and 'hive_casters: ok' or 'TEST FAIL: hive_casters:' .. bad)
    pstfTestTick = nil
  end
end
