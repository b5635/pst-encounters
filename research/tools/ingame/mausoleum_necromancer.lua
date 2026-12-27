-- The Mausoleum's necromancer (XQTNEC) stays dead: the first one lives, dies and is noted; the next one removes herself.
-- Run in the Mausoleum (save 000700026): D:\pst-ee-forever\tools\itest.ps1 -Lua <this file> -Save 000700026 -Timeout 120 -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'necromancer: ok|TEST FAIL'
local n, tno, X, Y, before, first, second = 0, nil, 0, 0, {}, nil, nil
local function ids() local t = {} for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end return t end
local function fresh() for k in pairs(ids()) do if not before[k] then return k end end end
local function make() before = ids() PSTF_EvalAs(tno, string.format('CreateCreature("XQTNEC",[%d.%d],0)', math.floor(X + 60), math.floor(Y + 30)), 1) end
local function fail(t) PSTF_Note('TEST FAIL: necromancer: ' .. t) pstfTestTick = nil end
function pstfTestTick()
  n = n + 1
  if n == 5 then tno = PSTF_PartyId(0) X, Y = PSTF_SpritePos(tno, 1) PSTF_EvalAs(tno, 'SetGlobal("XQ_TOMB_NECR_DEAD","GLOBAL",0)', 1) end
  if n == 10 then make() end
  if n == 14 then first = fresh() if not first then return fail('the first one did not appear') end end
  if n == 60 then
    if not ids()[first] then return fail('the first one did not stay') end
    PSTF_EvalAs(first, 'Kill(Myself)', 1)
  end
  if n == 200 then make() end
  if n == 202 then second = fresh() PSTF_Note('necromancer: second ' .. tostring(second)) end
  if n == 260 then
    if fresh() then return fail('the second one stayed') end
    PSTF_Note('necromancer: ok') pstfTestTick = nil
  end
end
