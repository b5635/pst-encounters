-- Encounter casters in the real game. Needs PST:EE Forever ([dev] lua=1) and this mod installed. From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\casters.lua -Timeout 500
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'; PSTF_FEEDBACK_LOG='1'} -Until 'casters: ok|TEST FAIL'
-- 1. Every caster casts each of its spells once with Spell: the engine must accept all of them (it refuses silently, and
--    refuses one that is not memorised).
--    Nine at once cut a few long casts short (orders from the console, not from a script: casters_own.lua has no cut), so
--    a spell that did not go off gets a second try by a new caster with nobody else casting.
-- 2. Three Bounty Hunter Priests next to the Nameless One, on their own script: no spell without a casting time, and
--    nothing they cast may hurt them (the party is held, so every HP they lose is their own Call Lightning).
-- 3. Three of them far away: Call Lightning must still be used. Forever's log says so: "casts SPPR301".
local LISTS = {  -- modgen.py CASTERS, buffs and heals last (cast on itself). XQTPRI and XQTMAG: mausoleum.lua, they die where Strahan is dead
  {'XQHEDG', {2107, 2115, 2207}, {2111, 2211}},
  {'XQHEDG2', {2107, 2207, 2213, 2301, 2405, 2506}, {2111, 2406}},
  {'XQXMAG', {2107, 2115, 2213, 2308, 2402}, {2209, 2211}},
  {'XQTIFH', {2218, 2201, 2202, 2213}, {2203}},
  {'XQWRCL', {1103, 1204}, {1303, 1102}},
  {'XQRATL', {2101, 2107, 2115, 2207}, {}},
  {'XQRATH', {2101, 2107, 2115, 2207, 2212, 2301}, {}},
  {'XQNECR', {2309, 2213, 2201, 2115, 2107}, {2304}},
  {'XQSKPR', {1103, 1204, 1301}, {1303}},
  {'XQBHMG', {2107, 2207, 2115, 2301, 2305, 2307}, {2216, 2211}},
  {'XQBHCL', {1301, 1204, 1105}, {1303, 1201, 1401}},
  {'XQMKM', {2107, 2115, 2202, 2301, 2402}, {2203, 2211}},
  {'XQMKC', {1103, 1204, 1301}, {1303, 1201, 1401}},
  {'XQSDMAG', {2107, 2115, 2101, 2202, 2301}, {2216}},
  {'XQBPIT', {2213, 2115, 2301, 2506}, {}},
  {'XQUBM1', {2107, 2115, 2207, 2301, 2305, 2405, 2506}, {2216, 2211}},
  {'XQUBM2', {2107, 2115, 2201, 2202, 2213, 2301, 2308, 2402, 2506}, {2408}},
  {'XQUCL1', {1103, 1204, 1301}, {1303, 1102}},
  {'XQUCL2', {1105, 1204, 1301}, {1101, 1102}},
  {'XQLIZS', {1103, 1204}, {1303, 1102}},
}
local STEP, CLOSE, FAR = 100, 900, 700
local AGAIN = 400  -- a second try: Spell walks into range first (Vampiric Touch is a touch), and Fire and Ice stops everybody for 10 s
local NEAR_AT = {{45, 25}, {-45, 25}, {0, -35}}
local FAR_AT = {{-300, 60}, {-280, 110}, {-260, 160}}
local n, phase, t0, tno, X, Y = 0, 0, 0, nil, 0, 0
local who, before, bad = {}, {}, {}
local P, near, again = {}, nil, nil
local function note(s) PSTF_Note('casters: ' .. s) end
local function ids()
  local t = {}
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do t[tonumber(id)] = true end
  return t
end
local function spawn(cre, x, y) before = ids() PSTF_EvalAs(tno, string.format('CreateCreature("%s",[%d.%d],0)', cre, x, y), 1) end
local function fresh() for id in pairs(ids()) do if not before[id] then return id end end end
local function heal()
  for i = 0, 7 do
    local q = PSTF_PartyId(i)
    if q and q ~= -1 then local _, _, h = PSTF_SpritePos(q, 1) if h and h < 500 then PSTF_SetHp(q, 900, 900) end end
  end
end
local function watch(p, name)  -- one priest on its own script
  local a, c = PSTF_Action(p.id, 1), PSTF_Casts(p.id)
  local x, y, h = PSTF_SpritePos(p.id, 1)
  if a == 31 then p.ticks = p.ticks + 1 end
  if c > p.casts then
    p.casts, p.n = c, p.n + 1
    note(string.format('%s %X cast %d: %d ticks of casting, %.0f px from the Nameless One', name, p.id, p.n, p.ticks,
      math.sqrt((x - X) ^ 2 + (y - Y) ^ 2)))
    if p.ticks < 6 then p.instant = p.instant + 1 end
    p.ticks = 0
  end
  if h < p.hp then
    note(string.format('%s %X lost %d HP', name, p.id, p.hp - h))
    p.lost = p.lost + p.hp - h
  end
  p.hp = h
  return x, y, a
end
local function sum(t)
  local s = {n = 0, instant = 0, lost = 0}
  for _, p in ipairs(t) do for k in pairs(s) do s[k] = s[k] + p[k] end end
  return s
end
-- spawns three priests in ticks 10..22 of a phase, then true
local function priests(k, at)
  local i, r = math.floor((k - 10) / 4) + 1, (k - 10) % 4
  if k < 10 then return false end
  if i > 3 then return true end
  if r == 0 then spawn('XQBHCL', math.floor(X + at[i][1]), math.floor(Y + at[i][2]))
  elseif r == 3 then
    local id = fresh()
    PSTF_SetHp(id, 3000, 3000)
    local x, y = PSTF_SpritePos(id, 1)
    P[i] = {id = id, casts = PSTF_Casts(id), n = 0, ticks = 0, instant = 0, hp = 3000, lost = 0, x = x, y = y}
  end
  return false
end
local function clear() for _, p in ipairs(P) do PSTF_EvalAs(p.id, 'DestroySelf()', 1) end P = {} end

function pstfTestTick()
  n = n + 1
  if n == 2 then
    tno = PSTF_PartyId(0)
    X, Y = PSTF_SpritePos(tno, 1)
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 then PSTF_EvalAs(q, 'ChangeAIScript("",0)', 1) end
    end
  end
  if n < 5 then return end
  if n % 5 == 0 then heal() end
  if n % 150 == 5 then  -- held: nobody of the party fights back
    for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_StatusFxApply(q, 109, 0, 2, 60) end end
  end
  local k = n - t0
  if phase == 0 then  -- spawn the nine, one per 4 ticks
    local i, s = math.floor((n - 5) / 4) + 1, (n - 5) % 4
    if i > #LISTS then phase, t0 = 1, n return end
    if s == 0 then spawn(LISTS[i][1], math.floor(X - 420 + 25 * i), math.floor(Y + 20 * i))
    elseif s == 3 then
      local id = fresh()
      if not id then PSTF_Note('TEST FAIL: casters: no ' .. LISTS[i][1]) pstfTestTick = nil return end
      who[i] = id
      PSTF_EvalAs(id, 'ChangeAIScript("",0)', 1)
      PSTF_SetHp(id, 3000, 3000)
    end
  elseif phase == 1 then
    local step = again and AGAIN or STEP
    local s, r = math.floor(k / step) + 1, k % step
    local any = false
    for i, L in ipairs(again and {} or LISTS) do
      local all = #L[2] + #L[3]
      if s <= all then
        any = true
        local own = s > #L[2]
        local sp = own and L[3][s - #L[2]] or L[2][s]
        if r == 1 then
          L.c = PSTF_Casts(who[i])
          PSTF_EvalAs(who[i], string.format('Spell(%s,%d)', own and 'Myself' or 'Player1', sp), 1)
        elseif r == STEP - 1 and PSTF_Casts(who[i]) ~= L.c + 1 then
          bad[#bad + 1] = {i = i, sp = sp, own = own, name = L[1] .. ':' .. sp}
          note(string.format('%s did not cast %d: action %d, state %X', L[1], sp, (PSTF_Action(who[i], 1)), (PSTF_State(who[i], 1))))
        end
      end
    end
    if not any and #bad > 0 and not again then again, bad, t0 = bad, {}, n return end
    if again then
      local e, q = again[s], r
      any = e ~= nil
      -- a cut spell is used up: the second try gets a new caster
      if e and q == 1 then
        for j, id in pairs(who) do PSTF_EvalAs(id, 'DestroySelf()', 1) who[j] = nil end  -- a crowd in the way stops a touch spell
      elseif e and q == 20 then  -- not in the same tick: the new one could get the id of one that is going
        spawn(LISTS[e.i][1], math.floor(X - 420 + 25 * e.i), math.floor(Y + 20 * e.i))
      elseif e and q == 24 then
        who[e.i] = fresh()
        PSTF_EvalAs(who[e.i], 'ChangeAIScript("",0)', 1)
        PSTF_SetHp(who[e.i], 3000, 3000)
      elseif e and q == 26 then
        e.c = PSTF_Casts(who[e.i])
        PSTF_EvalAs(who[e.i], string.format('Spell(%s,%d)', e.own and 'Myself' or 'Player1', e.sp), 1)
      elseif e and q == step - 1 and PSTF_Casts(who[e.i]) ~= e.c + 1 then
        local state = PSTF_State(who[e.i], 1)
        note(string.format('second try, %s: action %d, state %s', e.name, (PSTF_Action(who[e.i], 1)), tostring(state)))
        -- one more try: state -1 is the id of somebody else who left the area, action 63 the 10 s for which Fire and Ice stops everybody
        e.tries = (e.tries or 0) + 1
        if e.tries < 2 then again[#again + 1] = e else bad[#bad + 1] = e end
      end
    end
    if not any then
      for _, e in ipairs(bad) do note('Spell refused: ' .. e.name) end
      for _, id in pairs(who) do PSTF_EvalAs(id, 'DestroySelf()', 1) end
      phase, t0 = 2, n
    end
  elseif phase == 2 then
    if priests(k, NEAR_AT) then
      for _, p in ipairs(P) do watch(p, 'near') end
      if k > CLOSE then near = sum(P) clear() phase, t0 = 3, n end
    end
  elseif phase == 3 then
    if priests(k, FAR_AT) then
      for _, p in ipairs(P) do
        local x, y, a = watch(p, 'far')
        if a ~= 31 and (x - p.x) ^ 2 + (y - p.y) ^ 2 > 900 then
          PSTF_EvalAs(p.id, string.format('JumpToPoint([%d.%d])', p.x, p.y), 1)
        end
      end
      if k > FAR then
        local far = sum(P)
        local s = string.format('refused %d; near: %d casts, %d instant, lost %d HP; far: %d casts, %d instant, lost %d HP',
          #bad, near.n, near.instant, near.lost, far.n, far.instant, far.lost)
        local good = #bad == 0 and near.n >= 6 and far.n >= 6 and near.instant + far.instant + near.lost + far.lost == 0
        PSTF_Note((good and 'casters: ok: ' or 'TEST FAIL: casters: ') .. s)
        pstfTestTick = nil
      end
    end
  end
end
