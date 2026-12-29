-- Collector mages component (14), real time: a Collector mage is neutral until the party attacks it. The party attacks
-- one that was given the Starved Dogs' team so that the game's Attack order picks it, and the mage must then turn
-- hostile and cast before it fights by hand.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\collector_attack.lua -Timeout 180
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'collector_attack: ok|TEST FAIL'
local n, tno, X, Y, before = 0, nil, 0, 0, {}
local mage, firstCast, early, done = nil, nil, nil, 0
local function note(s) PSTF_Note('collector_attack: ' .. s) end
local function ids() local t = {} for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end return t end
function pstfTestTick()
  n = n + 1
  if n == 2 then
    tno = PSTF_PartyId(0)
    X, Y = PSTF_SpritePos(tno, 1)
    PSTF_EvalAs(tno, 'SetGlobal("AR0109_Visited","GLOBAL",1)', 1)
  end
  if n == 5 then
    before = ids()
    PSTF_EvalAs(tno, string.format('CreateCreature("XQCMAG",[%d.%d],0)', math.floor(X - 100), math.floor(Y)), 1)
  end
  if n == 8 then
    for k in pairs(ids()) do if not before[k] then mage = {id = k} end end
    if not mage then PSTF_Note('TEST FAIL: collector_attack: no mage') pstfTestTick = nil return end
    PSTF_EvalAs(mage.id, 'ChangeTeam(Myself,STARVED_DOGS)', 1)
    PSTF_SetHp(mage.id, 3000, 3000)
    mage.c0 = PSTF_Casts(mage.id)
    mage.acts, mage.last = '', -1
  end
  if n < 30 then return end
  if n % 5 == 0 then for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end end
  if n == 90 then
    PSTF_Actors(500)
    if PSTF_Casts(mage.id) ~= mage.c0 then
      PSTF_Note('TEST FAIL: collector_attack: cast while neutral')
      pstfTestTick = nil
      return
    end
    PSTF_EvalAs(tno, 'Attack([NEUTRAL.0.STARVED_DOGS])', 1)
  end
  if n > 90 and mage then
    local a = PSTF_Action(mage.id, 1)
    done = PSTF_Casts(mage.id) - mage.c0
    if done == 0 and (a == 3 or a == 134) and not early then early = n end
    if a ~= mage.last and #mage.acts < 200 then mage.acts = mage.acts .. ' ' .. n .. ':' .. a mage.last = a end
    if done > 0 and not firstCast then
      firstCast = n
      note(string.format('attacked at 90, first spell at %d, action %d, actions%s', n, a, mage.acts))
      for i = 0, 7 do
        local q = PSTF_PartyId(i)
        if q and q ~= -1 then
          PSTF_EvalAs(q, 'ClearActions(Myself)', 1)
          local _, _, h = PSTF_SpritePos(q, 1)
          if h and h < 500 then PSTF_SetHp(q, 900, 900) end
        end
      end
    end
  end
  if (firstCast and n >= firstCast + 300) or n > 1500 then
    local ok = firstCast and not early
    note(string.format('casts %d, first spell at %s, hand attack before it at %s, actions%s; party action %s',
      done, tostring(firstCast), tostring(early), mage.acts, tostring(PSTF_Action(tno, 1))))
    PSTF_Note(ok and 'collector_attack: ok' or ('TEST FAIL: collector_attack: ' ..
      (early and 'fought by hand before its first spell' or 'never cast after being attacked')))
    pstfTestTick = nil
  end
end
