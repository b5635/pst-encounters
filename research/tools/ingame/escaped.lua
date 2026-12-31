-- Escaped prisoners component (24), the real area: Curst Underground (AR0708) has eleven Trelons, the four prisoners who took the
-- place of the others and the five who are made once. All nine are hostile. Script check: the party's hit points are reset.
-- The save must not have been in AR0708. From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000700048 -Lua D:\pst-encounters\research\tools\ingame\escaped.lua -Timeout 120
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'escaped: ok|TEST FAIL'
local WANT = {Trelon = 11, ['Escaped Minotaur'] = 1, ['Escaped Yuan-ti'] = 1, ['Escaped Prisoner'] = 4, ['Escaped Sorceress'] = 1,
              ['Escaped Tiefling'] = 1, ['Escaped Bariaur'] = 1}
local n, mark = 0, nil
function pstfTestTick()
  n = n + 1
  if n == 2 then PSTF_EvalAs(PSTF_PartyId(0), 'TeleportParty("AR0708",[1361.2623],0)', 1) end
  if n < 5 then return end
  if n % 5 == 0 then for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end end
  if PSTF_AreaRes() ~= 'AR0708' then if n > 400 then PSTF_Note('TEST FAIL: escaped: never reached AR0708') pstfTestTick = nil end return end
  mark = mark or n
  if n < mark + 40 then return end
  local c, bad, all = {}, '', ''
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    local name = Infinity_FetchString(tonumber(ref)) or '?'
    c[name] = (c[name] or 0) + 1
    if string.find(name, '^Escaped') then
      local _, _, _, ea = PSTF_Side(tonumber(id))
      if ea ~= 255 then bad = bad .. ' ' .. name .. ' has EA ' .. tostring(ea) .. ';' end
    end
  end
  for name, want in pairs(WANT) do
    all = all .. string.format(' %s %d;', name, c[name] or 0)
    if (c[name] or 0) ~= want then bad = bad .. string.format(' %s: %d, wanted %d;', name, c[name] or 0, want) end
  end
  PSTF_Note((bad == '' and 'escaped: ok:' or 'TEST FAIL: escaped:' .. bad) .. all)
  pstfTestTick = nil
end
