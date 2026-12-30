-- Wererat shamans component (21), real time: the new level 4 wererat priest (XQWSHM) stays neutral, then casts its
-- memorised spells once hostile (Spell + HaveSpell, never ForceSpell), and heals itself under half hp. It keeps the
-- game's wererat scripts in the section slots; this spawns the creature alone, like village_mage.lua.
-- Script check, like the older caster tests: hp is raised so the shaman gets to use all its spells; do not use it to
-- judge difficulty.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\wererats.lua -Timeout 180
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'wererats: ok|TEST FAIL'
local n, tno, X, Y, before, bad = 0, nil, 0, 0, {}, ''
local id, c0, acts, early, last = nil, 0, '', false, nil
local phase, healAt, healDone, beforeHeal = 0, nil, nil, 0
local function note(s) PSTF_Note('wererats: ' .. s) end
local function ids() local t = {} for k in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(k)] = true end return t end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) end
  if n == 5 then before = ids() PSTF_EvalAs(tno, string.format('CreateCreature("XQWSHM",[%d.%d],0)', math.floor(X - 430), math.floor(Y - 25)), 1) end
  if n == 8 and not id then
    for k in pairs(ids()) do if not before[k] then id = k end end
    if not id then PSTF_Note('TEST FAIL: wererats: no XQWSHM') pstfTestTick = nil return end
    c0 = PSTF_Casts(id)
    PSTF_SetHp(id, 3000, 3000)
    local th, ac, hp, maxhp = PSTF_Stats(id)
    local cls = PSTF_Class(id)
    note(string.format('XQWSHM class %s, thac0 %s, ac %s, hp %s/%s', tostring(cls), tostring(th), tostring(ac), tostring(hp), tostring(maxhp)))
    check(cls == 3, 'not a priest (class ' .. tostring(cls) .. ')')
    check(th == 17 and ac == 6 and maxhp == 25, 'not the game wererat stats')
  end
  if n < 30 then return end
  if n % 5 == 0 then
    for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end
    if id and phase < 2 then PSTF_SetHp(id, 3000, 3000) end
  end
  if not id then return end
  local a = PSTF_Action(id, 1)
  local done = PSTF_Casts(id) - c0
  if done == 0 and (a == 3 or a == 134) and not early then early = n end
  if a ~= last and #acts < 240 then acts = acts .. ' ' .. n .. ':' .. a last = a end
  if phase == 0 and n == 90 then
    check(done == 0, 'cast while neutral')
    PSTF_EvalAs(id, 'Enemy()', 1)
    phase = 1
  end
  if phase == 1 and n > 90 then
    if done >= 4 then
      note(string.format('XQWSHM cast %d before the heal, actions%s', done, acts))
      check(not early, 'fought by hand before its first spell')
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
      note(string.format('XQWSHM cast %d of 4 before the heal, actions%s', done, acts))
      PSTF_Note('TEST FAIL: wererats: the shaman did not use its spells')
      pstfTestTick = nil
    end
  end
  if phase == 2 and healAt and not healDone and n >= healAt then
    beforeHeal = done
    PSTF_SetHp(id, 500, 3000)
    healDone = n
    local _, _, h = PSTF_SpritePos(id, 1)
    note(string.format('XQWSHM hp set to %s (was %d casts)', tostring(h), beforeHeal))
  end
  if phase == 2 and healDone and n >= healDone + 300 then
    local _, _, h = PSTF_SpritePos(id, 1)
    note(string.format('XQWSHM casts after being hurt: %d (was %d, hp %s, actions%s)', done, beforeHeal, tostring(h), acts))
    check(done > beforeHeal, 'the shaman did not heal')
    check(not early, 'fought by hand before its first spell')
    PSTF_Note(bad == '' and 'wererats: ok' or 'TEST FAIL: wererats:' .. bad)
    pstfTestTick = nil
  end
end
