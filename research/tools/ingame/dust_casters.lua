-- Dustman casters component (13), real time: the level 1 mage/priest and the level 2 guard mage/priest, each with the
-- game's own Dustman script in the default slot below our override. They stay neutral until attacked, then cast their
-- memorised spells (the guard mage twice, the guard priest Curse and later Cure Light Wounds when hurt) and do not fight
-- by hand before their first spell. Script check, like the older caster tests: hp is raised so every caster gets to use
-- all its spells; do not use it to judge difficulty.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\dust_casters.lua -Timeout 220
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'dust_casters: ok|TEST FAIL'
local WHO = {
  {'XQDM1', -250, -75, '0100dm1a', 1},  -- level 1 mage: one Magic Missile
  {'XQDP1', -250, -25, '0100dm1a', 1},  -- level 1 priest: one Curse
  {'XQDM7', -250, 25, '0201gd1', 2},    -- Dustman Guard mage: two Magic Missiles
  {'XQDP7', -250, 75, '0201gd1', 1},    -- Dustman Guard priest: Curse, later Cure Light Wounds
}
local n, tno, X, Y, before, bad = 0, nil, 0, 0, {}, ''
local phase, healAt, healDone = 0, nil, nil
local function note(s) PSTF_Note('dust_casters: ' .. s) end
local function ids() local t = {} for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end return t end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) end
  for i, w in ipairs(WHO) do
    if n == 5 + 4 * i then before = ids() PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', w[1], math.floor(X + w[2]), math.floor(Y + w[3])), 1) end
    if n == 8 + 4 * i then
      for k in pairs(ids()) do if not before[k] then w.id = k end end
      if not w.id then PSTF_Note('TEST FAIL: dust_casters: no ' .. w[1]) pstfTestTick = nil return end
      PSTF_EvalAs(w.id, string.format('ChangeAIScript("%s",DEFAULT)', w[4]), 1)  -- as the INI gives it
      w.c0, w.acts, w.early = PSTF_Casts(w.id), '', false
      PSTF_SetHp(w.id, 3000, 3000)
    end
  end
  if n < 30 then return end
  if n % 5 == 0 then
    for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end
    if phase < 2 then for _, w in ipairs(WHO) do if w.id then PSTF_SetHp(w.id, 3000, 3000) end end end
  end
  for i, w in ipairs(WHO) do
    local a = PSTF_Action(w.id, 1)
    w.done = PSTF_Casts(w.id) - w.c0
    if w.done == 0 and (a == 3 or a == 134) and not w.early then w.early = n end
    if a ~= w.last and #w.acts < 240 then w.acts = w.acts .. ' ' .. n .. ':' .. a w.last = a end
  end
  if n == 90 then
    PSTF_Actors(500)
    for i, w in ipairs(WHO) do check(w.done == 0, w[1] .. ' cast while neutral') end
    PSTF_EvalAs(tno, 'Attack([NEUTRAL.0.DUSTMAN])', 1)
    phase = 1
  end
  if phase == 1 and n > 90 then
    local all = true
    for _, w in ipairs(WHO) do if w.done < w[5] then all = false end end
    if all then
      PSTF_Actors(500)
      for i, w in ipairs(WHO) do
        note(string.format('%s casts %d, actions%s', w[1], w.done, w.acts))
        check(w.done >= w[5], w[1] .. ' cast only ' .. tostring(w.done))
        check(not w.early, w[1] .. ' fought by hand before its first spell')
      end
      for i = 0, 7 do
        local q = PSTF_PartyId(i)
        if q and q ~= -1 then
          PSTF_EvalAs(q, 'ClearActions(Myself)', 1)
          PSTF_EvalAs(q, string.format('JumpToPoint([%d.%d])', math.floor(X + 900), math.floor(Y + 40 * i)), 1)
        end
      end
      healAt = n + 20
      phase = 2
    elseif n > 1500 then
      PSTF_Note('TEST FAIL: dust_casters: the casters did not use their first spells')
      pstfTestTick = nil
      return
    end
  end
  if phase == 2 and healAt and not healDone and n >= healAt then
    local w = WHO[4]
    w.beforeHeal = w.done
    PSTF_SetHp(w.id, 500, 3000)
    PSTF_EvalAs(w.id, 'Enemy()', 1)
    healDone = n
    local _, _, h = PSTF_SpritePos(w.id, 1)
    note(string.format('%s hp set to %d (was %d casts)', w[1], h or -1, w.beforeHeal))
  end
  if phase == 2 and healDone and n >= healDone + 300 then
    PSTF_Actors(900)
    local w = WHO[4]
    local _, _, h = PSTF_SpritePos(w.id, 1)
    note(string.format('%s casts after being hurt: %d (was %d, hp %s)', w[1], w.done, w.beforeHeal, tostring(h)))
    check(w.done > w.beforeHeal, 'the guard priest did not heal')
    PSTF_Note(bad == '' and 'dust_casters: ok' or 'TEST FAIL: dust_casters:' .. bad)
    pstfTestTick = nil
  end
end
