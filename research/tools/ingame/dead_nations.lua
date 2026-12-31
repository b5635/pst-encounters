-- Dead Nations component (25), the real area (AR1500), real time:
--   1. two Skeleton Priests, two Skeleton Mages and thirteen plain Skeletons stand there, the new ones at peace.
--   2. the party hits a priest: he raises the area's alarm (Undead_Alert), and he and a mage cast before they fight by hand.
--   3. Acaste's own hits paralyse somebody. PST:EE Forever's ghoul paralysis is off for this, or it could be the one that did it.
-- Script check: hit points are reset; do not judge difficulty by it. The save must not have been in AR1500. From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000700048 -Lua D:\pst-encounters\research\tools\ingame\dead_nations.lua -Timeout 280
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'dead_nations: ok|TEST FAIL'
local n, step, t, tno, bad, S = 0, 1, 0, nil, '', {}
local function note(s) PSTF_Note('dead_nations: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' note('BAD ' .. s) end end
local function act(s) PSTF_EvalAs(tno, s, 1) end
local function all(name)
  local r = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    if Infinity_FetchString(tonumber(ref)) == name then r[#r + 1] = tonumber(id) end
  end
  return r
end
local function party(f) for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then f(q) end end end
local function ea(id) local _, _, _, e = PSTF_Side(id) return e end
local function near(name)
  local x, y = PSTF_SpritePos(tno, 1)
  local best, d
  for _, id in ipairs(all(name)) do
    local a, b = PSTF_SpritePos(id, 1)
    local e = (a - x) ^ 2 + (b - y) ^ 2
    if not d or e < d then best, d = id, e end
  end
  return best
end
local function next_step() step, t, S = step + 1, 0, {} end
local function casts(name, min)  -- the nearest one of that name uses its spells
  if t == 40 then S.id = near(name) S.c0 = 0 end
  if not S.id then return end
  PSTF_SetHp(S.id, 3000, 3000)
  local c, a = PSTF_Casts(S.id), PSTF_Action(S.id, 1)
  if c == 0 and (a == 3 or a == 134) and not S.early then S.early = true check(false, name .. ' fought by hand before the first spell') end
  if c >= min then note(name .. ' cast ' .. c) next_step()
  elseif t > 1200 then check(false, string.format('%s cast only %d of %d', name, c, min)) next_step() end
end
local steps = {
  function()
    if t == 1 then act('TeleportParty("AR1500",[1570.1660],0)') end
    if PSTF_AreaRes() ~= 'AR1500' then
      if t > 400 then PSTF_Note('TEST FAIL: dead_nations: never reached AR1500') pstfTestTick = nil end
      return
    end
    S.at = S.at or t
    if t < S.at + 40 then return end
    local p, m, k = all('Skeleton Priest'), all('Skeleton Mage'), all('Skeleton')
    note(string.format('%d priests, %d mages, %d plain skeletons, %d Acaste', #p, #m, #k, #all('Acaste')))
    check(#p == 2 and #m == 2 and #k == 13 and #all('Acaste') == 1, 'wanted 2 priests, 2 mages, 13 skeletons and Acaste')
    for _, r in ipairs({p, m}) do for _, id in ipairs(r) do check(ea(id) == 128, 'a caster is not neutral: ' .. tostring(ea(id))) end end
    PSTF_GhoulTouch(0)
    next_step()
  end,
  function()
    if t % 40 == 1 then act('AttackReevaluate([NEUTRAL.UNDEAD.SKELETON.CLERIC],30)') end
    if PSTF_Trigger(tno, 0x400F, 1, '', 'AR1500Undead_Alert', 1) == 1 then
      check(ea(near('Skeleton Priest')) == 255, 'the priest who was hit is not hostile')
      note('alarm after ' .. t .. ' ticks')
      next_step()
    elseif t > 900 then check(false, 'no alarm after the party attacked a priest') next_step() end
  end,
  function() casts('Skeleton Priest', 2) end,  -- of 4: he stands in melee, and a hit spoils the spell being cast
  function() if t == 1 then act('TeleportParty("AR1500",[2120.1960],0)') end casts('Skeleton Mage', 3) end,
  function()
    if t == 1 then act('TeleportParty("AR1500",[2260.2880],0)') end
    if t < 40 then return end
    local a = near('Acaste')
    if not a then check(false, 'Acaste is gone') return next_step() end
    PSTF_SetHp(a, 3000, 3000)
    party(function(q)
      local left = PSTF_HasEffect(q, 109, 1)
      if left > 0 and not S.held then S.held = true note(string.format('somebody is paralysed after %d ticks, %d ticks left', t, left)) end
    end)
    if S.held then next_step() elseif t > 1500 then check(false, 'Acaste paralysed nobody') next_step() end
  end,
}
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 5 then return end
  if n % 3 == 0 then party(function(q) PSTF_SetHp(q, 900, 900) end) end
  t = t + 1
  if steps[step] then return steps[step]() end
  PSTF_Note(bad == '' and 'dead_nations: ok' or 'TEST FAIL: dead_nations:' .. bad)
  pstfTestTick = nil
end
