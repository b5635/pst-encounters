-- Enemies placed with the editor (mod/editor_changes.json): do they turn up, does the one nobody sees stay where it was put, do the
-- others fight, and do they outlive an ambush's clean-up (a new XQ_GEN)?
-- Three are the game's own creatures with the mod's AI (XG<id>.CRE); the mage must cast.
-- Before: place these four in AR0400 (editor.bat), build and install the mod:
--   SDMAGE at 1800, 1850   SKELG1 at 2330, 1850   WERERAT at 2267, 781   XQCUT at 2200, 1850
-- From D:\pst-ee-forever (the save stands in AR0400 at 2072, 1879):
--   tools\itest.ps1 -Save 000000126 -Lua D:\pst-encounters\research\tools\ingame\placed.lua -Timeout 150
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'placed: ok|TEST FAIL'
local WANT = {{'starved dog mage in sight', 1800, 1850, true, 1}, {'giant skeleton in sight', 2304, 1836, true},  -- the game moves it aside for a bystander
  {'cutthroat in sight', 2200, 1850, true}, {'wererat out of sight', 2267, 781, false}}  -- last: casts at least
local n, tno, bad = 0, nil, ''
local function note(s) PSTF_Note('placed: ' .. s) end
local function alive(want)
  for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do if tonumber(id) == want then return true end end
  return false
end
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 3 then return end
  for _, w in ipairs(WANT) do
    if not w.id then  -- whoever stands on the spot in the first moments
      for id in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),%-?%d+;') do
        local x, y = PSTF_SpritePos(tonumber(id), 1)
        if x and math.abs(x - w[2]) < 25 and math.abs(y - w[3]) < 25 then
          w.id, w.c0, w.acts, w.fought = tonumber(id), PSTF_Casts(tonumber(id)), '', false
          PSTF_SetHp(w.id, 3000, 3000)
        end
      end
    else
      local a = PSTF_Action(w.id, 1)
      if a ~= w.last and #w.acts < 150 then w.acts = w.acts .. ' ' .. n .. ':' .. tostring(a) w.last = a end
      if a == 3 or a == 134 or PSTF_Casts(w.id) > w.c0 then w.fought = true end
    end
  end
  if n % 5 == 0 then
    for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_SetHp(q, 900, 900) end end
  end
  if n == 150 then PSTF_EvalAs(tno, 'SetGlobal("XQ_GEN","GLOBAL",5)', 1) end
  if n < 400 then return end
  for _, w in ipairs(WANT) do
    if not w.id then bad = bad .. ' no ' .. w[1]
    elseif not alive(w.id) then bad = bad .. ' ' .. w[1] .. ' vanished'
    else
      local x, y = PSTF_SpritePos(w.id, 1)
      local moved = math.sqrt((x - w[2]) ^ 2 + (y - w[3]) ^ 2)
      note(string.format('%s: %.0f px from its spot, %d casts, actions%s', w[1], moved, PSTF_Casts(w.id) - w.c0, w.acts))
      if w[4] ~= w.fought then bad = bad .. ' ' .. w[1] .. (w[4] and ' did not fight' or ' fought') end
      if w[5] and PSTF_Casts(w.id) - w.c0 < w[5] then bad = bad .. ' ' .. w[1] .. ' did not cast' end
      if not w[4] and moved > 30 then bad = bad .. ' ' .. w[1] .. ' walked off' end
    end
  end
  PSTF_Note(bad == '' and 'placed: ok' or 'TEST FAIL: placed:' .. bad)
  pstfTestTick = nil
end
