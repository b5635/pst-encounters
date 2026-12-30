-- Curst component (20): actor counts in AR0700, AR0701 and AR0702, as the component leaves them, in a save that
-- has not visited Curst. A fixed quarter of the generic guard actors are Curst Officers, a quarter of the town thugs
-- are Curst Mages, one guard in front of Vhailor is the Curst Guard Captain, three guards are removed, and the
-- guard and two officers are added near Trias's cage. Script check, not a difficulty test: the party is kept alive
-- with hit points reset so the counts can be read.
-- From D:\pst-ee-forever (a save that has never been in Curst, e.g. 000700048 On To Ragpicker's Square):
--   tools\itest.ps1 -Save 000700048 -Lua D:\pst-encounters\research\tools\ingame\curst.lua -Timeout 260
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'curst: ok|TEST FAIL'
local AREAS = {
  {res = 'AR0700', spot = {1024, 1500}, minGuards = 13, officers = 3, mages = 3, minThugs = 9, captains = 0},
  {res = 'AR0701', spot = {1024, 1500}, minGuards = 6,  officers = 2, mages = 1, minThugs = 4, captains = 0},
  {res = 'AR0702', spot = {1024, 1500}, guards = {43, 53}, officers = 13, mages = 0, thugs = 0, captains = 1},
}
local n, tno, bad = 0, nil, ''
local phase, arrived, scanAt, travelAt = 0, nil, nil, nil
local function note(s) PSTF_Note('curst: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function finish(msg)
  note(msg)
  PSTF_Note((bad == '' and 'curst: ok' or ('TEST FAIL: curst:' .. bad)) .. (msg and (' (' .. msg .. ')') or ''))
  pstfTestTick = nil
end
local function actors()
  local out = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    out[tonumber(id)] = {ref = tonumber(ref), name = Infinity_FetchString(tonumber(ref))}
  end
  return out
end
local function holdParty()
  for i = 0, 7 do
    local q = PSTF_PartyId(i)
    if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end
  end
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 5 then return end
  if n % 5 == 0 then holdParty() end

  local a = AREAS[phase + 1]
  if not a then return end
  if not arrived then
    if not travelAt then travelAt = n end
    if n == 5 or (phase > 0 and n % 40 == 0) then
      if PSTF_AreaRes() ~= a.res then
        PSTF_EvalAs(tno, string.format('TeleportParty("%s",[%d.%d],0)', a.res, a.spot[1], a.spot[2]), 1)
      end
    end
    if PSTF_AreaRes() == a.res then
      arrived, scanAt = n, n + 30
    elseif n > travelAt + 300 then
      finish('never reached ' .. a.res)
    end
    return
  end
  if n < scanAt then return end
  local c = {}
  for _, x in pairs(actors()) do
    c[x.name] = (c[x.name] or 0) + 1
  end
  note(string.format('%s: %d guards, %d officers, %d captains, %d thugs, %d mages',
    a.res, c['Curst Guard'] or 0, c['Curst Officer'] or 0, c['Curst Guard Captain'] or 0,
    c['Curst Thug'] or 0, c['Curst Mage'] or 0))
  local g, th = c['Curst Guard'] or 0, c['Curst Thug'] or 0
  local goodGuard
  if a.guards then goodGuard = (g == a.guards[1] or g == a.guards[2])
  else goodGuard = g >= a.minGuards end
  check(goodGuard, a.res .. ': found ' .. tostring(g) .. ' Curst Guards')
  check((c['Curst Officer'] or 0) == a.officers, a.res .. ': found ' .. tostring(c['Curst Officer'] or 0) .. ' Curst Officers, wanted ' .. a.officers)
  check((c['Curst Guard Captain'] or 0) == a.captains, a.res .. ': found ' .. tostring(c['Curst Guard Captain'] or 0) .. ' captains, wanted ' .. a.captains)
  if a.thugs then
    check(th == a.thugs, a.res .. ': found ' .. tostring(th) .. ' Curst Thugs, wanted ' .. a.thugs)
  else
    check(th >= a.minThugs, a.res .. ': found ' .. tostring(th) .. ' Curst Thugs, wanted at least ' .. a.minThugs)
  end
  check((c['Curst Mage'] or 0) == a.mages, a.res .. ': found ' .. tostring(c['Curst Mage'] or 0) .. ' Curst Mages, wanted ' .. a.mages)
  phase, arrived, travelAt = phase + 1, nil, nil
  if phase >= #AREAS then finish('') end
end
