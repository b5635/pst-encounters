-- What the BG2/IWD sprites that are not flesh leave behind when hit: PST:EE Forever's data/hitmat.2da needs a row per sprite, or
-- the creature counts as flesh and bleeds. One hit each through Forever's own PSTF_GoreHit, which answers with the material.
-- Run it after a new port. Real time, party held; no hit points or stats are changed.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\blood.lua -Timeout 90
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'blood: ok|TEST FAIL'
local LIST = {  -- code, name, material
  {'XQRMEE', 'Earth Elemental', 'STONE'}, {'XQRMWE', 'Water Elemental', 'SPIRIT'}, {'XQRMMA', 'Magma Elemental', 'FIRE'},
  {'XQRMFE', 'Fire Elemental', 'FIRE'}, {'XQCSHD', 'Large Shadow', 'SHADOW'}, {'XQRSHM', 'Shambling Mound', 'STONE'},
  {'XQELEL', 'Earth Elemental', 'STONE'}, {'XQELES', 'Lesser Earth Elemental', 'STONE'}, {'XQRMAE', 'Air Elemental', 'SPIRIT'},
  {'XQELAS', 'Lesser Air Elemental', 'SPIRIT'}, {'XQPLAB', 'Animated Armour', 'HOLLOW'}, {'XQPLAD', 'Animated Armour', 'HOLLOW'},
  {'XQPLAG', 'Tarnished Sentry', 'HOLLOW'}, {'XQSKM', 'Skeleton', 'BONE'}, {'XQSKW', 'Skeleton Warrior', 'ARMORED_BONE'},
  {'XQSKF', 'Bone Fiend', 'BONE'}, {'XQMINO', 'Minotaur', 'FLESH'},
}
local n, tno, X, Y, i, t, id, bad = 0, nil, 0, 0, 0, 99, nil, ''
local function find(name)
  for a, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do if Infinity_FetchString(tonumber(ref)) == name then return tonumber(a) end end
end
function pstfTestTick()
  n = n + 1
  if n == 5 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) end
  if n < 10 then return end
  if t > 20 then
    if id then PSTF_EvalAs(id, 'DestroySelf()', 1) end
    i, t, id = i + 1, 0, nil
    if not LIST[i] then
      PSTF_Note(bad == '' and 'blood: ok' or 'TEST FAIL: blood:' .. bad)
      pstfTestTick = nil
      return
    end
  end
  t = t + 1
  local L = LIST[i]
  if t == 4 then PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', L[1], X + 60, Y + 30), 1) end
  if t == 14 then
    id = find(L[2])
    local m = id and PSTF_GoreHit(id, 2) or 'did not appear'
    PSTF_Note(string.format('blood: %s %s: %s', L[1], L[2], m))
    if tostring(m):upper() ~= L[3] then bad = bad .. ' ' .. L[1] .. ' ' .. m .. ' not ' .. L[3] .. ';' end
  end
end
