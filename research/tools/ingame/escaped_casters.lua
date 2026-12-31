-- Escaped prisoners component (24), real time: the Yuan-ti (level 10 priest) and the Sorceress (level 9 mage), one after the other,
-- use their spells before they fight by hand, and the Yuan-ti heals himself under half his hit points.
-- Script check: hit points are raised so that they live long enough; do not judge difficulty by it. From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\escaped_casters.lua -Timeout 280
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'escaped_casters: ok|TEST FAIL'
-- min: fewer than they have (8 and 13). The party is kept from hitting back (Wait), as a hit spoils the spell being cast; Ice Knife and Force Missiles
-- also wait for a foe further away.
local WHO = {{res = 'XQEYUA', cls = 3, hp = 48, min = 6, heal = true}, {res = 'XQESOR', cls = 1, hp = 36, min = 7}}
local n, k, t, id, c0, before, bad, early, healed, X, Y, tno = 0, 1, 0, nil, 0, {}, '', false, nil, 0, 0, nil
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function ids() local r = {} for i in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do r[tonumber(i)] = true end return r end
local function done()
  PSTF_EvalAs(id, 'DestroySelf()', 1)
  k, t, id, early, healed = k + 1, 0, nil, false, nil
  if k > #WHO then PSTF_Note(bad == '' and 'escaped_casters: ok' or 'TEST FAIL: escaped_casters:' .. bad) pstfTestTick = nil end
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) end
  if n < 5 then return end
  if n % 5 == 0 then for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) if n % 10 == 0 then PSTF_EvalAs(q, 'Wait(2)', 1) end end end end
  t = t + 1
  local w = WHO[k]
  if t == 5 then before = ids() PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', w.res, math.floor(X - 330), math.floor(Y - 25)), 1) end
  if t == 8 then
    for i in pairs(ids()) do if not before[i] then id = i end end
    if not id then PSTF_Note('TEST FAIL: escaped_casters: no ' .. w.res) pstfTestTick = nil return end
    local _, _, _, max = PSTF_Stats(id)
    check(PSTF_Class(id) == w.cls and max == w.hp, w.res .. ' class ' .. tostring(PSTF_Class(id)) .. ' hp ' .. tostring(max))
    c0 = PSTF_Casts(id)
    PSTF_SetHp(id, 3000, 3000)
  end
  if not id then return end
  local cast, a = PSTF_Casts(id) - c0, PSTF_Action(id, 1)
  if cast == 0 and (a == 3 or a == 134) and not early then early = true check(false, w.res .. ' fought by hand before its first spell') end
  if not healed then
    if t % 5 == 0 then PSTF_SetHp(id, 3000, 3000) end
    if cast >= w.min then
      PSTF_Note(string.format('escaped_casters: %s cast %d in %d ticks', w.res, cast, t))
      if not w.heal then return done() end
      healed = {t = t, cast = cast}
      PSTF_SetHp(id, 1000, 3000)
    elseif t > 1500 then check(false, string.format('%s cast only %d of %d', w.res, cast, w.min)) return done() end
  else
    if cast > healed.cast then PSTF_Note('escaped_casters: ' .. w.res .. ' healed himself') return done() end
    if t > healed.t + 1200 then check(false, w.res .. ' did not heal himself') return done() end
  end
end
