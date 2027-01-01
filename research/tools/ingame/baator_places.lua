-- Baator component (23), the two story places and the pit fiend outside Fhjull's home. Four runs in one:
--   1. Outlands: no pit fiend for a party that has not met the Pillar or that betrayed Fhjull; one for a party that kept quiet, once.
--   2. Pillar of Skulls: one marilith on the way in, she comes at the party, and she is gone when the Blood War cutscene
--      runs. The cutscene goes through to its end (the party is put back in Baator). She does not come a second time.
--   3. Fhjull's home: the attack starts with a Pit Fiend in the Cornugon's place, the cutscene ends, the fiends go for Fhjull and
--      leave the party alone.
--   4. The party hits one of them (Demons_Hostile): the pit fiend casts at the party.
-- Script check, not a difficulty test: the party is held and its hit points are reset. From D:\pst-ee-forever:
--   tools\itest.ps1 -Save 000700182 -Lua D:\pst-encounters\research\tools\ingame\baator_places.lua -Timeout 280
--     -Env @{PSTF_TEST_TICK='1'; PSTF_TBC_NOFIGHT='1'} -Until 'baator_places: ok|TEST FAIL'
local n, tno, bad, step, mark, S = 0, nil, '', 1, 0, {}
local function note(s) PSTF_Note('baator_places: ' .. s) end
local function check(ok, s) if not ok then bad = bad .. ' ' .. s .. ';' note('BAD ' .. s) end end
local watch
local queue = {}  -- one action a tick: of several in one tick only the last one runs
local function act(s) queue[#queue + 1] = s end
local function set(v, area, x) act(string.format('SetGlobal("%s","%s",%d)', v, area, x)) end
local function is(v, area, x) return PSTF_Trigger(tno, 0x400F, x, '', area .. v, 1) == 1 end
local function value(v, area) for x = 0, 12 do if is(v, area, x) then return x end end end
local function go(area, x, y) act(string.format('TeleportParty("%s",[%d.%d],0)', area, x, y)) end
local function all(name)
  local t = {}
  for id, ref in string.gmatch(PSTF_ActorRefs(), '(%-?%d+),(%-?%d+);') do
    if Infinity_FetchString(tonumber(ref)) == name then t[#t + 1] = tonumber(id) end
  end
  return t
end
local function party(f) for i = 0, 7 do local q = PSTF_PartyId(i) if q and q ~= -1 then f(q) end end end
local function hp(id) return select(3, PSTF_SpritePos(id, 1)) or 0 end
local function next_step() step, mark, S = step + 1, n, {} end
local STEPS
local function finish()
  PSTF_Note(bad == '' and 'baator_places: ok' or 'TEST FAIL: baator_places:' .. bad)
  pstfTestTick = nil
end
-- area, x, y, what to set before, how long to wait there, check
local function visit(prep, area, x, y, wait, f)
  return function(t)
    if t == 1 then prep() end
    if t >= 6 and not queue[1] and not watch and not S.gone then S.gone = t go(area, x, y) end
    if S.gone and t > S.gone + 3 and PSTF_AreaRes() == area then
      S.at = S.at or n
      if n - S.at >= wait then f() next_step() end
    end
  end
end
local function nothing() end
STEPS = {
  visit(function() set('XQ_OUTL_PIT', 'GLOBAL', 0) set('Pillar', 'GLOBAL', 0) set('Evil_Fhjull_1', 'GLOBAL', 0) end, 'AR1100', 3400, 700, 50,
    function() check(#all('Pit Fiend') == 0, 'a pit fiend before the Pillar') check(#all('Marilith') == 0, 'a marilith in the Outlands') end),
  -- Fhjull's home first with the flags of a traitor, then the Outlands again: nobody waits there
  visit(function() set('Pillar', 'GLOBAL', 1) set('Evil_Fhjull_1', 'GLOBAL', 1) end, 'AR1000', 718, 413, 30, nothing),
  visit(nothing, 'AR1100', 3400, 700, 50, function() check(#all('Pit Fiend') == 0, 'a pit fiend outside for a traitor') end),
  visit(function() set('Evil_Fhjull_1', 'GLOBAL', 0) end, 'AR1000', 718, 413, 30, nothing),
  visit(nothing, 'AR1100', 3400, 700, 50, function()
    local p = all('Pit Fiend')
    check(#p == 1, #p .. ' pit fiends outside, not 1')
    if p[1] then note(string.format('Outlands: pit fiend at %d,%d', PSTF_SpritePos(p[1], 1))) end
  end),
  visit(function() set('XQ_PILL_MARI', 'GLOBAL', 0) end, 'AR1001', 447, 1777, 20, function()
    local m = all('Marilith')
    check(#m == 1, #m .. ' mariliths at the Pillar, not 1')
    if m[1] then note(string.format('Pillar: marilith at %d,%d', PSTF_SpritePos(m[1], 1))) end
  end),
  function(t)  -- walk up to her: she comes at them
    if t == 1 then S.m = all('Marilith')[1] if S.m then S.x, S.y = PSTF_SpritePos(S.m, 1) end act('JumpToPoint([700.1500])') end
    if not S.m then next_step() return end
    local a = PSTF_Action(S.m, 1)
    if a == 3 or a == 134 then note('the marilith attacks after ' .. t .. ' ticks') next_step()
    elseif t > 300 then check(false, 'the marilith never attacked, action ' .. a) next_step() end
  end,
  function(t)  -- the Blood War cutscene, set off by the game's own trigger on the way out (1001TRG1)
    if t == 1 then set('Pillar', 'GLOBAL', 1) set('Evil_Fhjull_1', 'GLOBAL', 1) act('JumpToPoint([110.1910])') end
    if PSTF_AreaRes() == 'AR1001' then
      S.lem = math.max(S.lem or 0, #all('Lemure'))
      if S.lem == 8 then
        S.at = S.at or t
        if t == S.at + 150 then S.seen = true check(#all('Marilith') == 0, 'the marilith is still there in the cutscene') end
      end
    elseif PSTF_AreaRes() == 'AR1000' then
      note(string.format('Blood War cutscene over after %d ticks, %d lemures', t, S.lem or 0))
      check(S.seen, 'the Blood War patrol did not come, or was cut short') next_step() return
    end
    if t > 2800 then check(false, 'the Blood War cutscene did not end') next_step() end
  end,
  visit(nothing, 'AR1001', 447, 1777, 60, function() check(#all('Marilith') == 0, 'a second marilith') end),
  visit(nothing, 'AR1101', 1313, 1169, 40, function() check(#all('Pit Fiend') == 0, 'a pit fiend at Fhjull\'s before the attack') end),
  function(t)
    if t == 1 then  -- 11: ten fiends to go until Fhjull calms down
      set('CutScene_2', 'AR1101', 1) set('Cutscene', 'AR1101', 11) set('Know_Pillar', 'AR1101', 1) set('Fiend_Fhjull', 'AR1101', 1) set('1101_Spawn_CutScene', 'GLOBAL', 1)
      set('Curst_Portal', 'GLOBAL', 1)  -- Fhjull's talk sets it; without it his death is the end of the game
    end
    S.pit = S.pit or all('Pit Fiend')[1]
    S.fh = S.fh or all('Fhjull Forked-Tongue')[1] or all('Crippled Cornugon')[1]
    if t % 150 == 0 then
      local w = 'tick ' .. t .. ':'
      for _, name in ipairs({'Pit Fiend', 'Red Abishai', 'Lemure', 'Fhjull Forked-Tongue', 'Crippled Cornugon'}) do
        for _, id in ipairs(all(name)) do
          local x, y, h = PSTF_SpritePos(id, 1)
          w = w .. string.format(' %s %d,%d hp %s action %d;', name, x, y, tostring(h), PSTF_Action(id, 1))
        end
      end
      note(w)
    end
    if t == 60 then
      note(string.format('the attack: %d pit fiends, %d cornugons, %d red abishai, %d lemures', #all('Pit Fiend'), #all('Cornugon'), #all('Red Abishai'), #all('Lemure')))
      check(#all('Pit Fiend') == 1 and #all('Cornugon') == 0 and #all('Red Abishai') == 3 and #all('Lemure') == 6, 'the attack is not 1 pit fiend, 3 red abishai, 6 lemures')
      if S.pit then S.x, S.y = PSTF_SpritePos(S.pit, 1) S.c0 = PSTF_Casts(S.pit) end
      S.hp = S.fh and hp(S.fh)
      if not S.pit then finish() return end
    end
    if t > 60 then
      if PSTF_Action(S.pit, 1) == 3 or PSTF_Action(S.pit, 1) == 134 then S.att = S.att or t end
      if S.fh and hp(S.fh) < S.hp then S.hurt = S.hurt or t end
      if S.att and S.hurt then
        note(string.format('pit fiend attacks after %d ticks, Fhjull hurt after %d; casts %d', S.att, S.hurt, PSTF_Casts(S.pit) - S.c0))
        check(PSTF_Casts(S.pit) == S.c0, 'the pit fiend cast at a party that left it alone')
        local pit = S.pit
        next_step() S.pit = pit
      elseif t > 1500 then
        check(false, string.format('no attack on Fhjull: attack %s, hurt %s, action %d', tostring(S.att), tostring(S.hurt), PSTF_Action(S.pit, 1)))
        local pit = S.pit
        next_step() S.pit = pit
      end
    end
  end,
  function(t)  -- the party hits him
    if t == 1 then S.c0 = PSTF_Casts(S.pit) check(is('Demons_Hostile', 'AR1101', 0), 'the fiends are hostile before anybody touched them') end
    if t % 40 == 2 and not S.on then  -- everybody, as Fhjull lasts only a few seconds and the fiends leave once he is dead
      for i = 0, 5 do local q = PSTF_PartyId(i) if q and q ~= -1 then PSTF_EvalAs(q, 'AttackReevaluate("Corn",30)', 1) end end
    end
    if t % 200 == 20 then
      local x, y = PSTF_SpritePos(PSTF_PartyId(0), 1)
      local px, py = PSTF_SpritePos(S.pit, 1)
      note(string.format('hit: party %d,%d action %d; pit fiend %d,%d action %d; area %s, game over %s, knows the Pillar %s', x, y, PSTF_Action(PSTF_PartyId(0), 1), px, py, PSTF_Action(S.pit, 1), tostring(PSTF_AreaRes()), tostring(value('Game_Over', 'GLOBAL')), tostring(value('Know_Pillar', 'AR1101'))))
    end
    if not S.on and is('Demons_Hostile', 'AR1101', 1) then S.on = t note('hostile after ' .. t .. ' ticks') end
    local c = PSTF_Casts(S.pit) - S.c0
    if c ~= S.last then note(c .. ' casts after ' .. t .. ' ticks') S.last = c end
    if c >= 2 then local pit = S.pit next_step() S.pit = pit
    elseif t > 1200 then check(false, 'hit by the party, the pit fiend cast only ' .. c .. ' spells') local pit = S.pit next_step() S.pit = pit end
  end,
  function(t)  -- his death counts for Fhjull, once
    if t == 1 then S.v = value('Cutscene', 'AR1101') PSTF_EvalAs(S.pit, 'Kill(Myself)', 1) end
    if t == 60 then
      local v = value('Cutscene', 'AR1101')
      note('fiends to go: ' .. tostring(S.v) .. ', after his death ' .. tostring(v))
      check(S.v and v == S.v - 1, 'his death was not counted once')
      next_step()
    end
  end,
}
function pstfTestTick()
  n = n + 1
  if n == 2 then tno = PSTF_PartyId(0) end
  if n < 5 then mark = n return end
  if n % 5 == 0 then party(function(q) PSTF_SetHp(q, 900, 900) end) end
  if not STEPS[step] then return finish() end
  local t = n - mark
  if queue[1] and not watch then
    local a = table.remove(queue, 1)
    local ok = PSTF_EvalAs(tno, a, 1)
    local v, area, x = string.match(a, 'SetGlobal%("([%w_]+)","(%w+)",(%d+)%)')
    if v then watch = {v, area, a, 0, tonumber(x)} end
    note(a .. ' -> ' .. tostring(ok))
  elseif watch then
    watch[4] = watch[4] + 1
    if is(watch[1], watch[2], watch[5]) then watch = nil
    elseif watch[4] > 200 then check(false, 'could not set ' .. watch[1]) watch = nil
    elseif watch[4] % 10 == 0 then PSTF_EvalAs(tno, watch[3], 1) end  -- he was busy: again
  end
  if t >= 1 then
    if t == 1 then note('step ' .. step) end
    if t > 3000 then check(false, 'step ' .. step .. ' is stuck in ' .. tostring(PSTF_AreaRes())) return finish() end
    STEPS[step](t)
  end
end
