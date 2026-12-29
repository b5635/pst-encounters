-- Catacombs component (15): the real AR1402, AR1403 and AR1404 as the component leaves them, in a save that has not
-- been there since it was installed. The world script (XQCAT) puts the crypts' dead in; the Ancient Skeleton Priest and Mage
-- cast their own memorised spells (Spell + HaveSpell, never ForceSpell), and AR1404's three cranium rats are Skeleton
-- Fiends at the same spots.
-- Real time, script check: the world-script spawns are polled for. The party is held with the hold status (as
-- casters.lua holds it) and its hit points are topped up so it survives the spells; the party does not fight back.
-- No levels, stats or dice are changed. The Ancient Skeleton Mage is watched until all 13 memorised spells are cast.
-- From D:\pst-ee-forever (use a save that has not loaded AR1402/AR1403 since component 15 was installed):
--   tools\itest.ps1 -Save 000700032 -Lua D:\pst-encounters\research\tools\ingame\catacombs.lua -Timeout 420
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'catacombs: ok|TEST FAIL'
local PLAN = {
  {area = 'AR1402', spot = {680, 700}, want = {['Large Shadow'] = 2, ['Ancient Skeleton Priest'] = 1},
   watch = {{name = 'Ancient Skeleton Priest', need = 5, endat = 1400}}},
  {area = 'AR1403', spot = {650, 1150},
   want = {['Ancient Skeleton Mage'] = 1, ['Skeleton Priest'] = 1, ['Skeleton Guardian'] = 1, ['Skeleton Warrior'] = 3},
   watch = {{name = 'Ancient Skeleton Mage', need = 13, endat = 2600}, {name = 'Skeleton Priest', need = 1, endat = 2600}}},
  {area = 'AR1404', spot = {700, 650}, want = {['Skeleton Fiend'] = 3}, none = {'Cranium Rat'}},
}
local n, tno, bad = 0, nil, ''
local phase, arrived, scanned, t0, watches = 1, nil, nil, 0, {}
local function note(s) PSTF_Note('catacombs: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' end end
local function actors()
  local out = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    out[tonumber(id)] = {ref = tonumber(ref), name = Infinity_FetchString(tonumber(ref))}
  end
  return out
end
local function finish(msg)
  note(msg)
  PSTF_Note((bad == '' and 'catacombs: ok' or ('TEST FAIL: catacombs:' .. bad)) .. (msg and (' (' .. msg .. ')') or ''))
  pstfTestTick = nil
end
local function counts(as)
  local c = {}
  for _, a in pairs(as) do c[a.name] = (c[a.name] or 0) + 1 end
  return c
end
local function next_phase()
  phase = phase + 1
  if phase > #PLAN then finish('all three areas checked') return end
  arrived, scanned, t0, watches = nil, nil, n, {}
end
local function start_phase()
  local p = PLAN[phase]
  PSTF_EvalAs(tno, string.format('TeleportParty("%s",[%d.%d],0)', p.area, p.spot[1], p.spot[2]), 1)
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 5 then return end
  if n % 20 == 5 then
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 then PSTF_StatusFxApply(q, 109, 0, 2, 60) end
    end
  end
  if n == 5 then start_phase() end
  if n % 5 == 0 then
    for i = 0, 7 do
      local q = PSTF_PartyId(i)
      if q and q ~= -1 then
        local _, _, h = PSTF_SpritePos(q, 1)
        if h and h < 500 then PSTF_SetHp(q, 900, 900) end
      end
    end
  end
  local p = PLAN[phase]
  if not p then return end
  if not arrived then
    if PSTF_AreaRes() == p.area then arrived = n return end
    if n - t0 > 1500 then
      check(false, 'never reached ' .. p.area)
      finish('never reached ' .. p.area)
    end
    if n - t0 > 0 and (n - t0) % 200 == 0 then start_phase() end
    return
  end
  if not scanned and n >= arrived + 5 and n % 5 == 0 then
    local as = actors()
    local c = counts(as)
    local ready = true
    for name, want in pairs(p.want) do if (c[name] or 0) < want then ready = false end end
    for _, name in ipairs(p.none or {}) do if (c[name] or 0) > 0 then ready = false end end
    if ready or n >= arrived + 300 then
      scanned = n
      local found = ''
      for name, want in pairs(p.want) do
        found = found .. string.format(' %s %d/%d', name, c[name] or 0, want)
        check((c[name] or 0) == want, p.area .. ': ' .. (c[name] or 0) .. ' ' .. name .. ' (wanted ' .. want .. ')')
      end
      for _, name in ipairs(p.none or {}) do
        found = found .. string.format(' %s %d (wanted 0)', name, c[name] or 0)
        check((c[name] or 0) == 0, p.area .. ': ' .. (c[name] or 0) .. ' ' .. name .. ' (wanted none)')
      end
      note(p.area .. ':' .. found)
      for _, w in ipairs(p.watch or {}) do
        local id
        for i, a in pairs(as) do if a.name == w.name then id = i break end end
        if id then
          watches[#watches + 1] = {id = id, name = w.name, need = w.need, endat = n + w.endat, c0 = 0,
                                  casts = 0, ticks = 0, instant = 0, first = true}
        end
      end
      if #watches == 0 then
        next_phase()
        if PLAN[phase] then start_phase() end
        return
      end
    end
  end
  if scanned and p.watch then
    local done = true
    for _, w in ipairs(watches) do
      local a, k = PSTF_Action(w.id, 1), PSTF_Casts(w.id)
      if a == 31 then w.ticks = w.ticks + 1 end
      if k > w.c0 then
        w.casts = w.casts + (k - w.c0)
        if w.first then w.first = false  -- it may have been cast before we started to watch
        elseif w.ticks < 6 then w.instant = w.instant + 1 end
        note(string.format('%s %X cast %d (%d casting ticks)', w.name, w.id, w.casts, w.ticks))
        w.c0, w.ticks = k, 0
      end
      if w.casts < w.need and n < w.endat then done = false end
    end
    if done or n > watches[#watches].endat then
      for _, w in ipairs(watches) do
        check(w.casts >= w.need, p.area .. ': ' .. w.name .. ' cast only ' .. w.casts .. ' spells (wanted ' .. w.need .. ')')
        check(w.instant == 0, p.area .. ': ' .. w.name .. ' cast without a casting time')
      end
      next_phase()
      if PLAN[phase] then start_phase() end
      return
    end
  end
end
