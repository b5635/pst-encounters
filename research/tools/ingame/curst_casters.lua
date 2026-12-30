-- Curst component (20), script check, real time: the Curst Officer and Curst Mage see the party, turn hostile and cast
-- their memorised spells on their own scripts; the Curst Guard Captain (level 12 cleric) casts too and heals a hurt
-- Curst Guard that calls for help. This is a script check, not a fight: enemy hit points are raised and the party is
-- held so the checks do not judge difficulty.
-- From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\curst_casters.lua -Timeout 320
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'curst_casters: ok|TEST FAIL'
local WHO = {
  {res = 'XQCOFF', min = 5, name = 'Curst Officer'},
  {res = 'XQCRMA', min = 4, name = 'Curst Mage'},
  {res = 'XQCCAP', min = 1, name = 'Curst Guard Captain'},
}
local GUARD = {'CRSTGRD', 'Curst Guard'}
local SPAWN_TICKS = {5, 9, 13, 17}
local n, tno, X, Y, before, bad = 0, nil, 0, 0, {}, ''
local C, guardId, healAt, healBefore = {}, nil, nil, 500
local function note(s) PSTF_Note('curst_casters: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function finish(msg)
  note(msg)
  PSTF_Note((bad == '' and 'curst_casters: ok' or ('TEST FAIL: curst_casters:' .. bad)) .. (msg and (' (' .. msg .. ')') or ''))
  pstfTestTick = nil
end
local function ids()
  local t = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end
  return t
end
local function newId()
  for id in pairs(ids()) do if not before[id] then return id end end
end
local function holdParty()
  for i = 0, 7 do
    local q = PSTF_PartyId(i)
    if q and q ~= -1 then
      local _, _, h = PSTF_SpritePos(q, 1)
      if h and h < 500 then PSTF_SetHp(q, 900, 900) end
    end
  end
end
local function findCreature(i)
  local id = newId()
  if not id then return end
  PSTF_SetHp(id, 3000, 3000)
  if i <= #WHO then
    C[i] = {id = id, res = WHO[i].res, name = WHO[i].name, min = WHO[i].min, casts0 = PSTF_Casts(id)}
  else
    guardId = id
    PSTF_EvalAs(id, 'ChangeTeam(Myself,49)', 1)
  end
  if i == 3 then PSTF_EvalAs(id, 'ChangeTeam(Myself,49)', 1) end  -- the captain's AR0702 team
end
function pstfTestTick()
  n = n + 1
  if n == 2 then
    tno = PSTF_PartyId(0)
    X, Y = PSTF_SpritePos(tno, 1)
  end
  if n < 5 then return end
  if n % 5 == 0 then holdParty() end

  for i, t in ipairs(SPAWN_TICKS) do
    if n == t then
      local res = (i <= #WHO) and WHO[i].res or GUARD[1]
      before = ids()
      PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', res,
        math.floor(X - 330 + 15 * i), math.floor(Y - 30 + 25 * i)), 1)
    elseif n == t + 3 then
      findCreature(i)
    end
  end
  for _, c in ipairs(C) do
    if n % 20 == 0 then PSTF_SetHp(c.id, 3000, 3000) end
  end
  if guardId and n % 20 == 0 and not healAt then
    PSTF_SetHp(guardId, 3000, 3000)
  end

  if n > 60 and not healAt and #C == #WHO and guardId then
    local ready = true
    for _, c in ipairs(C) do
      if PSTF_Casts(c.id) - c.casts0 < c.min then ready = false end
    end
    if ready then
      PSTF_SetHp(guardId, healBefore, 3000)
      PSTF_EvalAs(guardId, 'Help()', 1)
      healAt = n
      local line = ''
      for _, c in ipairs(C) do
        line = line .. string.format(' %s %d casts;', c.name, PSTF_Casts(c.id) - c.casts0)
      end
      note('cast before the heal test:' .. line .. ' hurt guard ' .. healBefore .. '/3000 now calls Help()')
      return
    end
    if n > 1200 then
      for _, c in ipairs(C) do
        note(string.format('%s: %d casts', c.name, PSTF_Casts(c.id) - c.casts0))
      end
      finish('not all of the Curst casters cast their first spells')
    end
    return
  end

  -- the game's guards call at every hit they take (0702GARD.BCS); a single call is lost when the captain is in the middle of a spell
  if healAt and (n - healAt) % 30 == 0 then PSTF_EvalAs(guardId, 'Help()', 1) end
  -- time enough for the officer's Fire and Ice (it stops everybody for 10 s) and for the captain's walk to the guard: the cure is a touch
  local _, _, now = PSTF_SpritePos(guardId or -1, 1)
  if healAt and (n >= healAt + 1000 or (n >= healAt + 60 and (now or 0) > healBefore)) then
    local _, _, h = PSTF_SpritePos(guardId, 1)
    local line = ''
    for _, c in ipairs(C) do
      line = line .. string.format(' %s %d casts;', c.name, PSTF_Casts(c.id) - c.casts0)
    end
    note(string.format('after Help(): guard hp %s (was %d);%s', tostring(h), healBefore, line))
    check((h or 0) > healBefore, 'the Curst Guard Captain did not heal the hurt guard (hp ' .. tostring(h) .. ')')
    for _, c in ipairs(C) do
      check(PSTF_Casts(c.id) - c.casts0 >= c.min, c.name .. ' cast only ' .. tostring(PSTF_Casts(c.id) - c.casts0))
    end
    finish('')
  end
end
