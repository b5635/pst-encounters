-- The Mercykiller ambush (group 17), a script check: nothing about the party or the enemies is changed but hits the held party takes.
-- 1. Murder 12, ten draws: no Mercykiller. 2. Murder 13: draws until one comes (12 in 100 each, 60 tries at most).
-- 3. Nobody is there who does not belong to the group, and one plain Mercykiller always is.
-- A draw is XQ_SPAWN 7 in an ambush map, the step where the area script picks a group; XQ_CLEAN removes the group before it.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\mercykillers.lua -Timeout 500
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'mercykillers: ok|TEST FAIL'
PSTF_CombatMode(0)  -- real time: Forever starts in the mode it was left in, and a turn-based fight would stop the clean-up
local LOW, HIGH = 10, 60
local n, step, t, draws, late = 0, 'go', 0, 0, 0
local function eval(s) PSTF_EvalAs(PSTF_PartyId(0), s, 1) end
local function set(k, v) eval(string.format('SetGlobal("%s","GLOBAL",%d)', k, v)) end
local function finish(s) PSTF_Note(s) pstfTestTick = nil end
local function names()
  local c, all, other = {}, 0, 0
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    local name = Infinity_FetchString(tonumber(ref))
    if string.find(name, 'Mercykiller', 1, true) then c[name], all = (c[name] or 0) + 1, all + 1
    else
      local mine
      for i = 0, 7 do if PSTF_PartyId(i) == tonumber(id) then mine = true end end
      if not mine then other = other + 1 end
    end
  end
  return c, all, other
end
function pstfTestTick()
  n, t = n + 1, t + 1
  if n < 20 then return end
  if n % 5 == 0 then
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 and n % 600 == 20 then PSTF_StatusFxApply(q, 109, 0, 2, 60) end
    end
  end
  if step == 'go' then set('XQ_FORCE', 10) step, t = 'wait', 0
  elseif step == 'wait' then
    if string.sub(PSTF_AreaRes(), 1, 4) == 'AR95' and t > 150 then step, t = 'clean', 0 end
    if t > 600 then finish('TEST FAIL: mercykillers: no ambush') end
  elseif step == 'clean' then
    if t == 1 then set('XQ_CLEAN', 1) end
    if t == 12 then set('Murder', draws < LOW and 12 or 13) end
    if t == 20 then
      local c, all, other = names()
      if all + other > 0 then  -- a creature needs a script pass to remove itself
        late = late + 1
        if late > 150 then return finish('TEST FAIL: mercykillers: the last group is still there') end
        t = 19
        return
      end
      late = 0
      set('XQ_SPAWN', 7)
    end
    if t == 60 then
      draws = draws + 1
      local c, all, other = names()
      if all + other == 0 then return finish('TEST FAIL: mercykillers: draw ' .. draws .. ' brought nobody') end
      if all > 0 then
        if other > 0 then return finish('TEST FAIL: mercykillers: somebody else came with them') end
        PSTF_Note(string.format('mercykillers: draw %d: %d plain, %d mage, %d cleric', draws, c['Mercykiller'] or 0, c['Mercykiller Mage'] or 0, c['Mercykiller Cleric'] or 0))
        if draws <= LOW then return finish('TEST FAIL: mercykillers: they came at Murder 12') end
        if not c['Mercykiller'] then return finish('TEST FAIL: mercykillers: no plain one') end
        return finish('mercykillers: ok')
      end
      if draws >= LOW + HIGH then return finish('TEST FAIL: mercykillers: none in ' .. HIGH .. ' draws at Murder 13') end
    end
    if t > 110 then t = 0 end  -- the area script waits 3 s after a spawn
  end
end
