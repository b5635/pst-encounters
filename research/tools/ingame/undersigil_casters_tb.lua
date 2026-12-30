PSTF_CombatMode(1)
-- The Undersigil casters in turn-based combat: all five on their own scripts, all created at once (as the area script
-- does), how many spells they start and how many go off. From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\undersigil_casters_tb.lua -Timeout 360
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_AUTOPARTY='1'; PSTF_FEEDBACK_LOG='1'} -Until 'undersigil_casters_tb: ok|TEST FAIL'
-- Fails when a caster casts nothing or more than it has memorised, or when a spell goes off with no casting time.
local MAX = {['Undersigil Battlemage'] = 13, ['Undersigil Cleric'] = 6, ['Lizardman Shaman'] = 6}
local LIST = {'XQUBM1', 'XQUBM2', 'XQUCL1', 'XQUCL2', 'XQLIZS'}
local OFFSET = {{330, 0}, {286, 165}, {165, 286}, {-286, -165}, {-85, -319}}  -- walkable, about 330 px from the party
local END = 3200
local n, tno, X, Y, before, C, got, spawned = 0, nil, 0, 0, nil, {}, {}, false
local function note(s) PSTF_Note('undersigil_casters_tb: ' .. s) end
local function ids()
  local t = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end
  return t
end
function pstfTestTick()
  n = n + 1
  if n == 2 then
    tno = PSTF_PartyId(0)
    X, Y = PSTF_SpritePos(tno, 1)
  end
  if n < 5 then return end
  if n % 5 == 0 then
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 then
        local _, _, h = PSTF_SpritePos(q, 1)
        if h and h < 500 then PSTF_SetHp(q, 900, 900) end
        if n % 600 == 5 and PSTF_TbcCurrent() == -1 then PSTF_StatusFxApply(q, 109, 0, 2, 60) end
      end
    end
  end
  if n == 10 then
    before = ids()
    for i, name in ipairs(LIST) do
      PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', name, X + OFFSET[i][1], Y + OFFSET[i][2]), i == 1 and 1 or 0)
    end
    spawned = true
  elseif spawned and n <= 200 then
    for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
      local idn, name = tonumber(id), Infinity_FetchString(tonumber(ref))
      if not before[idn] and MAX[name] and not got[idn] then
        got[idn] = true
        PSTF_SetHp(idn, 3000, 3000)
        C[#C + 1] = {id = idn, name = name, casts = PSTF_Casts(idn), done = 0, cut = 0, instant = 0, t = 0, hp = 3000}
      end
    end
    if n == 200 then
      local found = #C
      if found < 5 then
        PSTF_Note(string.format('TEST FAIL: undersigil_casters_tb: only %d of 5 casters appeared', found))
        pstfTestTick = nil
        return
      end
    end
  end
  for _, c in ipairs(C) do
    local a, k = PSTF_Action(c.id, 1), PSTF_Casts(c.id)
    local _, _, h = PSTF_SpritePos(c.id, 1)
    local casting = a == 31
    if casting then c.t = c.t + 1 end
    if k > c.casts then
      c.done = c.done + k - c.casts
      if c.t < 6 then c.instant = c.instant + 1 end
      c.casts, c.t = k, 0
    elseif not casting and c.t > 0 then
      c.cut = c.cut + 1
      note(string.format('%s cut after %d ticks: now action %d, state %X, HP %+d', c.name, c.t, a, PSTF_State(c.id, 1), h - c.hp))
      c.t = 0
    end
    c.hp = h
  end
  if n > END then
    local done, cut, bad = 0, 0, ''
    for _, c in ipairs(C) do
      note(string.format('%s: %d went off, %d cut, %d instant', c.name, c.done, c.cut, c.instant))
      done, cut = done + c.done, cut + c.cut
      if c.done > MAX[c.name] then bad = bad .. ' ' .. c.name .. ' over its spells' end
      if c.done == 0 then bad = bad .. ' ' .. c.name .. ' cast nothing' end
      if c.instant > 0 then bad = bad .. ' ' .. c.name .. ' instant' end
    end
    if done == 0 then bad = bad .. ' no spells at all' end
    PSTF_Note((bad == '' and 'undersigil_casters_tb: ok: ' or 'TEST FAIL: undersigil_casters_tb:' .. bad .. ': ') .. done .. ' went off, ' .. cut .. ' cut')
    pstfTestTick = nil
  end
end
