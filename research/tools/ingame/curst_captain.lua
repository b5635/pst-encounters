-- The Curst Guard Captain (component 20) at his real post in the prison (AR0702), in a fight that plays naturally: nobody's hit points or
-- stats are touched and the party plays itself. Logs every spell and every hit by hand, and at what hit points. From D:\pst-ee-forever, turn-based:
--   tools\itest.ps1 -Save 000700175 -Lua D:\pst-encounters\research\tools\ingame\curst_captain.lua -Timeout 420
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_AUTOPARTY='2'} -Until 'curst_captain: ok|TEST FAIL'
-- Fails when he goes for somebody by hand before he has cast, or casts fewer than 2 spells although he lived for 3 of his turns.
local n, tno, cap, c0, last, at, casts = 0, nil, nil, 0, nil, nil, 0
local melee, first, turns, cur, c1, lost = 0, nil, 0, nil, 0, 0
local function note(s) PSTF_Note('curst_captain: ' .. s) end
local function done(bad)
  note(string.format('%d spells, %d more that failed or were refused, %d attacks by hand (%s), %d turns', casts, lost, melee, first or 'spell first', turns))
  PSTF_Note(bad and 'TEST FAIL: curst_captain: ' .. bad or 'curst_captain: ok')
  pstfTestTick = nil
end
function pstfTestTick()
  n = n + 1
  if n == 5 then tno = PSTF_PartyId(0) PSTF_EvalAs(tno, 'TeleportParty("AR0702",[4060.1010],0)', 1) end
  if n < 10 or PSTF_AreaRes() ~= 'AR0702' then if n > 900 then done('never reached AR0702') end return end
  at = at or n
  if not cap then
    for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
      if Infinity_FetchString(tonumber(ref)) == 'Curst Guard Captain' then cap = tonumber(id) end
    end
    if cap then c0 = PSTF_Casts(cap) note('there') elseif n > at + 200 then done('no captain') end
    return
  end
  local x, y, hp = PSTF_SpritePos(cap, 1)
  local a, k = PSTF_Action(cap, 1), PSTF_Casts(cap) - c0
  local who = PSTF_TbcCurrent()
  if who ~= cur then cur = who if who == cap then turns = turns + 1 note(string.format('turn %d, hp %s', turns, tostring(hp))) end end
  if k ~= c1 then
    c1 = k
    if last == 31 then casts = casts + 1 end  -- 113 is his charm (KNOTCHRM), used by Forever's enemy item code: not one of his spells
    note(string.format('%s off, %d spells, hp %s, tick %d', last == 31 and 'spell' or 'item', casts, tostring(hp), n - at))
  elseif last == 31 and a ~= 31 then lost = lost + 1 end
  if a ~= last then
    note(string.format('action %s, hp %s, at %s,%s, tick %d', tostring(a), tostring(hp), tostring(x), tostring(y), n - at))
    if a == 3 or a == 134 then
      melee = melee + 1
      if casts == 0 and last ~= 31 then first = 'by hand first' end
    end
    last = a
  end
  if not hp or hp <= 0 then
    return done(first or turns >= 3 and casts < 2 and 'only ' .. casts .. ' spells in ' .. turns .. ' turns' or nil)
  end
  if n > at + 9000 then done(casts < 2 and 'only ' .. casts .. ' spells' or first) end
end
