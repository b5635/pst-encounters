-- Tenement of Thugs component (12): when the tenement's alarm goes off (Tenement_Alarm of the area AR0403), the two Starved Dog
-- Mages leave their rooms for the Nameless One, as the game's own thugs do. Until 2026-12-30 they read a wrong variable and stayed.
-- From D:\pst-ee-forever, with a save that has not been in AR0403:
--   tools\itest.ps1 -Save 000000045 -Lua D:\pst-encounters\research\tools\ingame\tenement_alarm.lua -Timeout 100
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'tenement_alarm: ok|TEST FAIL'
local n, tno, mark, M = 0, nil, nil, {}
local function note(s) PSTF_Note('tenement_alarm: ' .. s) end
local function done(bad)
  PSTF_Note(bad and 'TEST FAIL: tenement_alarm: ' .. bad or 'tenement_alarm: ok')
  pstfTestTick = nil
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) PSTF_EvalAs(tno, 'TeleportParty("AR0403",[2100.2900],0)', 1) end
  if n < 5 then return end
  if n % 5 == 0 then
    for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end
  end
  if PSTF_AreaRes() ~= 'AR0403' then if n > 400 then done('never reached AR0403') end return end
  mark = mark or n
  if n == mark + 60 then
    local all = {}
    for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
      local name = Infinity_FetchString(tonumber(ref))
      all[name] = (all[name] or 0) + 1
      if name == 'Starved Dog Mage' then
        local x, y = PSTF_SpritePos(tonumber(id), 1)
        M[#M + 1] = {id = tonumber(id), x = x, y = y, far = 0}
      end
    end
    for k, v in pairs(all) do note(v .. ' ' .. k) end
  elseif n > mark + 60 then
    local early = n <= mark + 120
    for _, m in ipairs(M) do
      local x, y = PSTF_SpritePos(m.id, 1)
      if x then m.far = math.max(m.far, math.sqrt((x - m.x) ^ 2 + (y - m.y) ^ 2)) end
    end
    if n == mark + 120 then
      for _, m in ipairs(M) do m.before, m.far = m.far, 0 end
      PSTF_EvalAs(tno, 'SetGlobal("Tenement_Alarm","AR0403",1)', 1)
    elseif n == mark + 420 then
      local moved = 0
      for _, m in ipairs(M) do
        note(string.format('mage at %d,%d: moved %.0f px before the alarm, %.0f px after', m.x, m.y, m.before, m.far))
        if m.before < 40 and m.far > 100 then moved = moved + 1 end
      end
      done(moved < 2 and moved .. ' mages came out, not 2' or nil)
    end
  end
end
