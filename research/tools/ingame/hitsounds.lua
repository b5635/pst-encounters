-- Every BG2/IWD sprite makes an armour hit sound that can be heard: one creature per sprite takes 1 crushing damage, and the
-- HIT_03 file of its PORT_ARMOR code (modgen.py) must be playing. HIT_03G (code 6) is silent, so nobody may have it.
-- Run it after a change to PORT_ARMOR. Real time, party held; no hit points or stats are changed.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\hitsounds.lua -Timeout 150
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'hitsounds: ok|TEST FAIL'
local LIST = {  -- code, name, letter of its hit sound (A + armour code)
  {'XQRMWE', 'Water Elemental', 'J'}, {'XQRMAE', 'Air Elemental', 'J'}, {'XQELAS', 'Lesser Air Elemental', 'J'},
  {'XQRMEE', 'Earth Elemental', 'D'}, {'XQELES', 'Lesser Earth Elemental', 'D'}, {'XQELEL', 'Earth Elemental', 'D'},
  {'XQRMMA', 'Magma Elemental', 'D'}, {'XQRMFE', 'Fire Elemental', 'K'}, {'XQRSHM', 'Shambling Mound', 'F'},
  {'XQCSHD', 'Large Shadow', 'J'}, {'XQPLAB', 'Animated Armour', 'C'}, {'XQPLAD', 'Animated Armour', 'C'},
  {'XQPLAG', 'Tarnished Sentry', 'C'}, {'XQSKM', 'Skeleton', 'E'}, {'XQSKW', 'Skeleton Warrior', 'C'},
  {'XQSKF', 'Bone Fiend', 'E'}, {'XQOROG', 'Orog', 'B'}, {'XQOROE', 'Orog Elite', 'C'}, {'XQOROC', 'Orog Chieftain', 'C'},
  {'XQYUAN', 'Yuan-ti Flesh Trader', 'F'}, {'XQYUAE', 'Yuan-ti Abomination', 'F'}, {'XQBPIT', 'Pit Fiend', 'F'},
  {'XQBMAR', 'Marilith', 'F'}, {'XQMINO', 'Minotaur', 'F'}, {'XQCBEET', 'Copper Beetle', 'F'}, {'XQBBET', 'Black Beetle', 'F'},
  {'XQRHINO', 'Rhinoceros Beetle', 'F'}, {'XQBHRN', 'Horned Devil', 'F'}, {'XQLIZE', 'Lizardman Elite', 'F'},
  {'XQLIZM', 'Lizardman', 'F'}, {'XQLIZB', 'Lizardman Brute', 'F'}, {'XQSALF', 'Fire Salamander', 'F'},
  {'XQSALC', 'Frost Salamander', 'F'}, {'XQDEMO', 'Demogorgon', 'F'},
}
local n, tno, X, Y, i, t, id, heard, bad = 0, nil, 0, 0, 0, 99, nil, '', ''
local function find(name)
  for a, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do if Infinity_FetchString(tonumber(ref)) == name then return tonumber(a) end end
end
local function playing()
  local s = ''
  for c in ('ABCDEFGHIJK'):gmatch('.') do if PSTF_SoundCopies('HIT_03' .. c) > 0 then s = s .. c end end
  return s
end
function pstfTestTick()
  n = n + 1
  if n == 5 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) end
  if n < 10 then return end
  if t > 34 then
    if i > 0 then
      local L = LIST[i]
      PSTF_Note(string.format('hitsounds: %s: %s, heard%s', L[1], id and L[2] or 'did not appear', heard == '' and ' nothing' or heard))
      if heard ~= ' ' .. L[3] then bad = bad .. ' ' .. L[1] .. (heard == '' and ' nothing' or heard) .. ' not ' .. L[3] .. ';' end
      if id then PSTF_EvalAs(id, 'DestroySelf()', 1) end
    end
    i, t, id, heard = i + 1, 0, nil, ''
    if not LIST[i] then
      PSTF_Note(bad == '' and 'hitsounds: ok' or 'TEST FAIL: hitsounds:' .. bad)
      pstfTestTick = nil
      return
    end
  end
  t = t + 1
  local L = LIST[i]
  if t == 4 then PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', L[1], X + 60, Y + 30), 1) end
  if t == 13 and playing() ~= '' then t = 12 end  -- the last creature's sound has to end first, or it counts for this one
  if t == 14 then
    id = find(L[2])
    if id then PSTF_EvalAs(id, 'ApplyDamage(Myself,1,0)', 1) end
  end
  if t > 14 then
    for c in playing():gmatch('.') do if not heard:find(c, 1, true) then heard = heard .. ' ' .. c end end
  end
end
