-- Village Mage (component 16): the Trash Warrens Mage's twin on the game's BVTHUG1 template. It stays neutral, then
-- casts its memorised spells once hostile (Spell + HaveSpell, never ForceSpell), in real time.
-- Script check, like the older caster tests: hp is raised so the mage gets to use all its spells; do not use it to
-- judge difficulty. It runs alone: both mages have Blindness, and the second one cannot blind an already blind party.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\village_mage.lua -Timeout 160
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'village_mage: ok|TEST FAIL'
local n, tno, X, Y, before, bad = 0, nil, 0, 0, {}, ''
local c0, id, acts, early, last = 0, nil, '', false, nil
local phase, spawned = 0, false
local function note(s) PSTF_Note('village_mage: ' .. s) end
local function ids() local t = {} for k in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(k)] = true end return t end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) end
  if n == 5 then before = ids() PSTF_EvalAs(tno, string.format('CreateCreature("XQVMAG",[%d.%d],0)', math.floor(X - 430), math.floor(Y - 25)), 1) end
  if n == 8 and not spawned then
    for k in pairs(ids()) do if not before[k] then id = k end end
    if not id then PSTF_Note('TEST FAIL: village_mage: no XQVMAG') pstfTestTick = nil return end
    spawned = true
    c0 = PSTF_Casts(id)
    PSTF_SetHp(id, 3000, 3000)
  end
  if n < 30 then return end
  if n % 5 == 0 then
    for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end
    if id then PSTF_SetHp(id, 3000, 3000) end
  end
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
    if done >= 5 then
      note(string.format('XQVMAG casts %d, actions%s', done, acts))
      check(done >= 5, 'cast only ' .. tostring(done))
      check(not early, 'fought by hand before its first spell')
      PSTF_Note(bad == '' and 'village_mage: ok' or 'TEST FAIL: village_mage:' .. bad)
      pstfTestTick = nil
    elseif n > 1200 then
      note(string.format('XQVMAG casts %d of 5, actions%s', done, acts))
      PSTF_Note('TEST FAIL: village_mage: the mage did not use its spells')
      pstfTestTick = nil
    end
  end
end
