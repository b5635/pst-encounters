-- Undersigil component (19): every new creature code is installed with its intended name. Spawns each one beside the
-- party, checks the name, then removes it. Real time, party held; no hit points or stats are changed.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\undersigil_creatures.lua -Timeout 160
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'undersigil_creatures: ok|TEST FAIL'
local CRE = {
  {'XQDEMO', 'Demogorgon'},
  {'XQUORO', 'Orog'}, {'XQUOROE', 'Orog Elite'}, {'XQUOROC', 'Orog Chieftain'},
  {'XQBBET', 'Black Beetle'}, {'XQCBEET', 'Copper Beetle'}, {'XQRHINO', 'Rhinoceros Beetle'},
  {'XQSALF', 'Fire Salamander'}, {'XQSALC', 'Frost Salamander'},
  {'XQMINO', 'Minotaur'}, {'XQMINL', 'Minotaur Lord'},
  {'XQLIZM', 'Lizardman'}, {'XQLIZE', 'Lizardman Elite'}, {'XQLIZB', 'Lizardman Brute'},
  {'XQLIZS', 'Lizardman Shaman'}, {'XQMARI', 'Marilith'},
  {'XQUBM1', 'Undersigil Battlemage'}, {'XQUBM2', 'Undersigil Battlemage'},
  {'XQUCL1', 'Undersigil Cleric'}, {'XQUCL2', 'Undersigil Cleric'},
  {'XQURDR', 'Undersigil Raider'}, {'XQUMRD', 'Undersigil Marauder'}, {'XQUMRB', 'Undersigil Marauder'},
}
local n, tno, X, Y, before, bad = 0, nil, 0, 0, {}, ''
local function note(s) PSTF_Note('undersigil_creatures: ' .. s) end
local function ids()
  local t = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end
  return t
end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) end
  local i = math.floor((n - 5) / 5) + 1
  local r = (n - 5) % 5
  if i >= 1 and i <= #CRE then
    if r == 0 then
      before = ids()
      PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', CRE[i][1],
        math.floor(X - 300 + 15 * (i % 20)), math.floor(Y - 120 + 25 * math.floor((i - 1) / 5))), 1)
    elseif r == 3 then
      local id
      for k in pairs(ids()) do if not before[k] then id = k end end
      if not id then
        check(false, 'no ' .. CRE[i][1])
      else
        local ref = 0
        for sid, sref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
          if tonumber(sid) == id then ref = tonumber(sref) end
        end
        local name = Infinity_FetchString(ref)
        check(name == CRE[i][2], string.format('%s is %s, not %s', CRE[i][1], tostring(name), CRE[i][2]))
        PSTF_EvalAs(id, 'DestroySelf()', 1)
      end
    end
  end
  if n > 5 + 5 * #CRE then
    PSTF_Note(bad == '' and 'undersigil_creatures: ok' or ('TEST FAIL: undersigil_creatures:' .. bad))
    pstfTestTick = nil
  end
end
