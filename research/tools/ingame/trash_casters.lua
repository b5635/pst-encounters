-- Trash Warrens thugs component (16), real time: the Trash Warrens Mage and Priest stay neutral, then cast their
-- memorised spells once they are hostile (Spell + HaveSpell, never ForceSpell), and the priest heals itself under half
-- hp. Script check, like the older caster tests: hp is raised so each caster gets to use all its spells; do not use it
-- to judge difficulty.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\trash_casters.lua -Timeout 220
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'trash_casters: ok|TEST FAIL'
local WHO = {
  {'XQTWMG', -430, -75, 5},  -- Blur, 2 Magic Missiles, Blindness, Ice Knife
  {'XQTMPR', -430, -25, 4},  -- Blessing, Curse, 2 Spiritual Hammers; heals later
}
local n, tno, X, Y, before, bad = 0, nil, 0, 0, {}, ''
local phase, healAt, healDone = 0, nil, nil
local function note(s) PSTF_Note('trash_casters: ' .. s) end
local function ids() local t = {} for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end return t end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) end
  for i, w in ipairs(WHO) do
    if n == 5 + 4 * i then before = ids() PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', w[1], math.floor(X + w[2]), math.floor(Y + w[3])), 1) end
    if n == 8 + 4 * i then
      for k in pairs(ids()) do if not before[k] then w.id = k end end
      if not w.id then PSTF_Note('TEST FAIL: trash_casters: no ' .. w[1]) pstfTestTick = nil return end
      w.c0, w.acts, w.early = PSTF_Casts(w.id), '', false
      PSTF_SetHp(w.id, 3000, 3000)
    end
  end
  if n < 30 then return end
  if n % 5 == 0 then
    for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end
    if phase < 2 then for _, w in ipairs(WHO) do if w.id then PSTF_SetHp(w.id, 3000, 3000) end end end
  end
  for _, w in ipairs(WHO) do
    local a = PSTF_Action(w.id, 1)
    w.done = PSTF_Casts(w.id) - w.c0
    if w.done == 0 and (a == 3 or a == 134) and not w.early then w.early = n end
    if a ~= w.last and #w.acts < 240 then w.acts = w.acts .. ' ' .. n .. ':' .. a w.last = a end
  end
  if n == 90 then
    for _, w in ipairs(WHO) do check(w.done == 0, w[1] .. ' cast while neutral') end
    for _, w in ipairs(WHO) do PSTF_EvalAs(w.id, 'Enemy()', 1) end
    phase = 1
  end
  if phase == 1 and n > 90 then
    local all = true
    for _, w in ipairs(WHO) do if w.done < w[4] then all = false end end
    if all then
      PSTF_Actors(500)
      for _, w in ipairs(WHO) do
        note(string.format('%s casts %d, actions%s', w[1], w.done, w.acts))
        check(w.done >= w[4], w[1] .. ' cast only ' .. tostring(w.done))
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
    elseif n > 1800 then
      for _, w in ipairs(WHO) do
        note(string.format('%s: %d of %d casts, actions%s', w[1], w.done, w[4], w.acts))
      end
      PSTF_Note('TEST FAIL: trash_casters: the casters did not use their first spells')
      pstfTestTick = nil
      return
    end
  end
  if phase == 2 and healAt and not healDone and n >= healAt then
    local w = WHO[2]
    w.beforeHeal = w.done
    PSTF_SetHp(w.id, 500, 3000)
    healDone = n
    local _, _, h = PSTF_SpritePos(w.id, 1)
    note(string.format('%s hp set to %d (was %d casts)', w[1], h or -1, w.beforeHeal))
  end
  if phase == 2 and healDone and n >= healDone + 300 then
    PSTF_Actors(900)
    local w = WHO[2]
    local _, _, h = PSTF_SpritePos(w.id, 1)
    note(string.format('%s casts after being hurt: %d (was %d, hp %s)', w[1], w.done, w.beforeHeal, tostring(h)))
    check(w.done > w.beforeHeal, 'the priest did not heal')
    PSTF_Note(bad == '' and 'trash_casters: ok' or 'TEST FAIL: trash_casters:' .. bad)
    pstfTestTick = nil
  end
end
