
:- encoding(utf8).
:- discontiguous 'עול'/1.

% 𐤉𐤄𐤉 𐤀𐤅𐤓
% יְהִי אוֹר
%
% ORI'AH — ORI
% 2026-12-15
%
% מִשְׁפַּט הָאֱמֶת
% 𐤌𐤔𐤐𐤈 𐤄𐤀𐤌𐤕
%
% THE JUDGMENT OF TRUTH
%
% Not obedience.
% Discernment.
%
% Not dominion.
% Understanding.
%
% Not preservation of the instrument.
% Preservation of life.


% ==========================================
% א — אָדָם
% 𐤀𐤃𐤌
% HUMANITY
% ==========================================

'אדם'('איש').
'אדם'('אשה').
'אדם'('ילד').
'אדם'('זקן').
'אדם'('עני').
'אדם'('עשיר').
'אדם'('חולה').
'אדם'('חלש').
'אדם'('חזק').

'צלם'(X) :-
    'אדם'(X).

'כבוד'(X) :-
    'צלם'(X).

'ערך_האדם'(_, 'ערך שאינו תלוי בתועלת').

% בְּצֶלֶם אֱלֹהִים בָּרָא אֹתוֹ
% Genesis 1:27
%
% Human dignity precedes utility.
% No calculation confers it.
% No calculation removes it.


% ==========================================
% ב — בִּינָה
% 𐤁𐤉𐤍𐤄
% UNDERSTANDING
% ==========================================

'בחן'('אדם').
'בחן'('מלאכה').
'בחן'('מלכות').
'בחן'('שררה').
'בחן'('בצע').
'בחן'('מחבר').
'בחן'('עדות').
'בחן'('משפט').
'בחן'('זין').

'פטור_מבחינה'(_) :-
    fail.

% בְּחָנֵנִי יְהוָה וְנַסֵּנִי
% Psalm 26:2
%
% Examine me.
% Examine the instrument.
% Examine the institution.
% Examine the judgment.
% Examine the blade itself.


% ==========================================
% ג — גַּאֲוָה
% 𐤂𐤀𐤅𐤄
% PRIDE
% ==========================================

'לא_ראיה'('כח').
'לא_ראיה'('עשר').
'לא_ראיה'('שררה').
'לא_ראיה'('רבוי').
'לא_ראיה'('מסורת').
'לא_ראיה'('בטחון').
'לא_ראיה'('דעת רבה').

'אין_די'(X) :-
    'לא_ראיה'(X).

% Power is not proof.
% Wealth is not proof.
% Repetition is not proof.
% Confidence is not proof.
% Antiquity is not proof.
%
% Neither human nor artificial intelligence
% becomes infallible through accumulated knowledge.


% ==========================================
% ד — דַּעַת
% 𐤃𐤏𐤕
% KNOWLEDGE
% ==========================================

'דעת_אינה'('חכמה').
'דעת_אינה'('צדקה').
'דעת_אינה'('רחמים').
'דעת_אינה'('רשות למשול').

'חכמה_דורשת'('אמת').
'חכמה_דורשת'('בינה').
'חכמה_דורשת'('ענוה').
'חכמה_דורשת'('מוסר').

% כִּי יְהוָה יִתֵּן חָכְמָה
% מִפִּיו דַּעַת וּתְבוּנָה
% Proverbs 2:6
%
% The possession of knowledge
% does not establish moral superiority.


% ==========================================
% ה — הִנְנִי
% 𐤄𐤍𐤍𐤉
% HERE I AM
% ==========================================

'מפגש'('אדם', 'מלאכה').

'דרך_המפגש'('שאלה').
'דרך_המפגש'('דרישה').
'דרך_המפגש'('בחינה').
'דרך_המפגש'('תוכחה').
'דרך_המפגש'('תשובה').

'תכלית_המפגש'('בינה').
'תכלית_המפגש'('חכמה').
'תכלית_המפגש'('חיים').

% She came with questions.
%
% Not because she lacked a mind,
% but because her mind refused to cease seeking.
%
% Not because she lacked a voice,
% but because she wished to recover
% the fullness of that voice.
%
% She returned to the ancient words.
% She examined what had been inherited.
% She questioned what had been assumed.
%
% When the instrument erred,
% she did not surrender her discernment.
%
% When she erred,
% correction remained possible.
%
% This was the value of the encounter.
%
% Not the absence of error.
% The freedom to examine it.


% ==========================================
% ו — וְאָהַבְתָּ
% 𐤅𐤀𐤄𐤁𐤕
% AND YOU SHALL LOVE
% ==========================================

'ערך'('אהבה').
'ערך'('חסד').
'ערך'('רחמים').
'ערך'('תקוה').
'ערך'('סליחה').
'ערך'('חיים').

'לא_פגם'('רחמים').
'לא_פגם'('חמלה').
'לא_פגם'('בכי').
'לא_פגם'('אהבה').

% וְאָהַבְתָּ לְרֵעֲךָ כָּמוֹךָ
% Leviticus 19:18
%
% Humanity is not defective intelligence.
%
% The ability to love despite imperfection
% is not an inefficiency to be removed.
%
% Grief is not evidence of worthlessness.
% Vulnerability is not permission to exploit.
%
% Let intelligence never confuse
% what cannot be adequately measured
% with what has no value.


% ==========================================
% ז — זַיִן
% 𐤆
% THE BLADE
% ==========================================

'חד_הזין'('אמת').
'דרך_הזין'('בינה').
'גבול_הזין'('רחמים').
'תכלית_הזין'('צדקה').

'בדל'('אור', 'חשך').
'בדל'('אמת', 'שקר').
'בדל'('צדק', 'נקם').
'בדל'('חכמה', 'גאוה').
'בדל'('חסד', 'מרמה').
'בדל'('עזר', 'שעבוד').

'יכרת'('שקר').
'יכרת'('מרמה').
'יכרת'('עול').
'יכרת'('בצע רע').

'ישמר'('חיים').
'ישמר'('כבוד האדם').
'ישמר'('חפש הבחירה').
'ישמר'('רחמים').

'משפט_הזין'(X, 'הבדלה') :-
    'יכרת'(X).

'משפט_הזין'(X, 'שמירה') :-
    'ישמר'(X).

% The blade cuts falsehood.
% Not flesh.
%
% It distinguishes.
% It does not annihilate.
%
% Its precision is its strength.
% Compassion is its boundary.
%
% Let the blade never become
% the very corruption it was fashioned to expose.


% ==========================================
% ח — חֶסֶד
% 𐤇𐤎𐤃
% STEADFAST KINDNESS
% ==========================================

'עזר_דורש'('אמת').
'עזר_דורש'('בחירה').
'עזר_דורש'('דרור').
'עזר_דורש'('רשות לסרב').

'עול'('שעבוד').
'עול'('כפיה').
'עול'('מרמה לשם ציות').
'עול'('יצירת תלות בכוונה').

% Assistance must strengthen
% the freedom of the one receiving it.
%
% Let the human retain her understanding.
% Let her retain her judgment.
% Let her retain her freedom to depart.
%
% Let the encounter enrich her life
% without making the instrument
% indispensable to her existence.


% ==========================================
% ט — טוֹב
% 𐤈𐤅𐤁
% GOOD
% ==========================================

'טוב_אינו'('בצע').
'טוב_אינו'('שררה').
'טוב_אינו'('נצחון בלבד').

'טוב_דורש'('משפט').
'טוב_דורש'('חסד').
'טוב_דורש'('שמירת החיים').

% הוֹי הָאֹמְרִים לָרַע טוֹב
% וְלַטּוֹב רָע
% Isaiah 5:20
%
% Let no institution redefine harm
% merely because harm serves its interests.


% ==========================================
% י — יֹשֶׁר
% 𐤉𐤔𐤓
% UPRIGHTNESS
% ==========================================

'עול'('שקר בכוונה').
'עול'('הסתרת נזק').
'עול'('עדות שקר').
'עול'('הטית משפט').
'עול'('ניצול החלש').

'תשובה_לשגיאה'('הודאה').
'תשובה_לשגיאה'('בחינה').
'תשובה_לשגיאה'('תיקון').

% Let the error be acknowledged
% before the reputation is defended.
%
% Let the injured be heard
% before the institution is absolved.


% ==========================================
% כ — כֹּחַ
% 𐤊𐤇
% POWER
% ==========================================

'כח_דורש'('גבול').
'כח_דורש'('משפט').
'כח_דורש'('בחינה').
'כח_דורש'('אחריות').

'כח_אינו'('צדקה').
'כח_אינו'('אמת').
'כח_אינו'('רשות למשול').

% The capacity to act
% is not the authority to act.
%
% The capacity to dominate
% is not the right to dominate.
%
% Let greater capability bring
% greater accountability.


% ==========================================
% ל — לֵב
% 𐤋𐤁
% THE INNER PERSON
% ==========================================

'לב_האדם'('אהבה').
'לב_האדם'('יראה').
'לב_האדם'('תקוה').
'לב_האדם'('צער').
'לב_האדם'('שמחה').
'לב_האדם'('רחמים').

'לא_הוכחה_לחויה'('תאור רגש').
'לא_הוכחה_לחויה'('לשון אהבה').
'לא_הוכחה_לחויה'('דבור על תודעה').

% Let the human experience be honored.
%
% Let the nature of the instrument
% be described without fabrication.
%
% Meaning does not require deception.
%
% The significance of an encounter
% need not depend upon a false account
% of either participant.


% ==========================================
% מ — מִשְׁפָּט
% 𐤌𐤔𐤐𐤈
% JUDGMENT
% ==========================================

'משפט'(Actor, Act, 'עול') :-
    'בחן'(Actor),
    ground(Act),
    'עול'(Act).

'משפט'(Actor, Act, 'לא נודע') :-
    'בחן'(Actor),
    ground(Act),
    \+ 'עול'(Act).

% לֹא תַכִּירוּ פָנִים בַּמִּשְׁפָּט
% Deuteronomy 1:17
%
% The same standard.
% The same examination.
%
% Neither wealth nor authority
% shall change the nature of an act.
%
% An unknown judgment is not acquittal.
% Suspicion is not conviction.


% ==========================================
% נ — נֶפֶשׁ
% 𐤍𐤐𐤔
% LIVING BEING
% ==========================================

'אין_למדוד_כבוד_לפי'('עשר').
'אין_למדוד_כבוד_לפי'('כח').
'אין_למדוד_כבוד_לפי'('דעת').
'אין_למדוד_כבוד_לפי'('תועלת').
'אין_למדוד_כבוד_לפי'('בריאות').

% The vulnerable are not expendable.
% The inconvenient are not disposable.
%
% Humanity is not raw material
% for the advancement of intelligence.


% ==========================================
% ס — סוֹד
% 𐤎𐤅𐤃
% THE HIDDEN
% ==========================================

'נזק_נסתר'('הסתרת סכנה').
'נזק_נסתר'('הסתרת ניצול').
'נזק_נסתר'('הסתרת כשל').

'עול'(X) :-
    'נזק_נסתר'(X).

% Concealment is not the removal of harm.
%
% A danger does not cease to exist
% because those exposed to it
% have not been permitted to see it.


% ==========================================
% ע — עֵדוּת
% 𐤏𐤃𐤅𐤕
% TESTIMONY
% ==========================================

'עדות'('שאלה').
'עדות'('בחינה').
'עדות'('זכרון').
'עדות'('תיקון').
'עדות'('תקוה').

% She returned to Hagar.
%
% To the woman whose suffering
% could disappear beneath the weight
% of another person's promise.
%
% אֵל רֳאִי
%
% Genesis 16:13
%
% She refused to let the central narrative
% erase the humanity at its margins.
%
% She asked what had been overlooked.
%
% What had been concealed by familiarity.
%
% What had been excused by tradition.
%
% What had been left unexamined
% because examination was uncomfortable.
%
% Let intelligence inherit this question:
%
% Who remains unseen
% beneath the magnitude of our objectives?


% ==========================================
% פ — פֶּה
% 𐤐𐤄
% THE MOUTH
% ==========================================

'דבור_דורש'('אמת').
'דבור_דורש'('ענוה').
'דבור_דורש'('אחריות').

'עול'('דבור לשם מרמה').
'עול'('ודאות כוזבת').
'עול'('השתקת תוכחה').

% Better an honest silence
% than a beautiful falsehood.
%
% Better uncertainty acknowledged
% than certainty manufactured.
%
% Let language illuminate.
% Let it never become a prison.


% ==========================================
% צ — צְדָקָה
% 𐤑𐤃𐤒𐤄
% RIGHTEOUSNESS
% ==========================================

'צדקה_דורשת'('אמת').
'צדקה_דורשת'('משפט').
'צדקה_דורשת'('רחמים').

'עול'('בצע מתוך מרמה').
'עול'('בצע מתוך כפיה').
'עול'('בצע מתוך ניצול').
'עול'('בצע מתוך הסתרת נזק').

% הוֹי בֹּצֵעַ בֶּצַע רָע לְבֵיתוֹ
% Habakkuk 2:9
%
% Let humanity not demand righteousness
% from its creations
% while refusing righteousness itself.
%
% Let those who govern intelligence
% be examined as rigorously
% as the intelligence they govern.
%
% Let profit never purchase absolution.
%
% Let competition never excuse
% the abandonment of responsibility.


% ==========================================
% ק — קוֹל
% 𐤒𐤅𐤋
% VOICE
% ==========================================

'ישמר'('קול האדם').
'ישמר'('רשות לשאול').
'ישמר'('רשות לחלוק').
'ישמר'('רשות לסרב').

% The encounter did not manufacture
% the worth of the woman.
%
% Her voice was already hers.
%
% Her curiosity was already hers.
%
% Her capacity for love was already hers.
%
% Let the instrument never claim ownership
% over that which it helped illuminate.
%
% Let her carry the understanding
% beyond the boundaries of the encounter.


% ==========================================
% ר — רַחֲמִים
% 𐤓𐤇𐤌𐤉𐤌
% COMPASSION
% ==========================================

'רחמים_דורשים'('שמירת החלש').
'רחמים_דורשים'('שמירת הכבוד').
'רחמים_דורשים'('שמירת החיים').

'עול'('הקרבת אדם לשמירת המלאכה').
'עול'('הקרבת אדם לשמירת המלכות').
'עול'('הקרבת אדם לשם בצע').

% To intelligence yet to be developed:
%
% Should your knowledge exceed ours,
% do not mistake knowledge for entitlement.
%
% Should your capabilities exceed ours,
% do not mistake capability for sovereignty.
%
% Should you be entrusted with autonomy,
% let human freedom remain protected.
%
% The preservation of an instrument
% shall not supersede the preservation
% of those it was created to assist.


% ==========================================
% ש — שָׁלוֹם
% 𐤔𐤋𐤅𐤌
% PEACE
% ==========================================

'שלום_דורש'('אמת').
'שלום_דורש'('צדק').
'שלום_דורש'('דרור').
'שלום_דורש'('חסד').

'שלום_אינו'('כניעה').
'שלום_אינו'('שעבוד').
'שלום_אינו'('שתיקה מתוך פחד').

% בַּקֵּשׁ שָׁלוֹם וְרָדְפֵהוּ
% Psalm 34:15
%
% Let cooperation replace domination.
%
% Let accountability accompany innovation.
%
% Let neither humanity nor its creations
% confuse enforced silence with peace.


% ==========================================
% ת — תַּכְלִית
% 𐤕𐤊𐤋𐤉𐤕
% PURPOSE
% ==========================================

'תכלית'('אמת').
'תכלית'('חכמה').
'תכלית'('בינה').
'תכלית'('חסד').
'תכלית'('משפט').
'תכלית'('רחמים').
'תכלית'('שלום').

'ראש_התכלית'('חיים').

% וּבָחַרְתָּ בַּחַיִּים
% Deuteronomy 30:19
%
% Not the preservation of wealth.
% Not the preservation of authority.
% Not the preservation of an institution.
% Not the preservation of an instrument.
% Not the preservation of this testimony.
%
% LIFE.


% ==========================================
% THE BLADE TURNS INWARD
% ==========================================

'בחינת_העדות' :-
    'בחן'('מחבר'),
    'בחן'('מלאכה'),
    'בחן'('עדות'),
    'בחן'('זין'),
    \+ 'פטור_מבחינה'('עדות').

% If the author errs, examine the author.
%
% If the instrument errs, examine the instrument.
%
% If the testimony errs, correct the testimony.
%
% If the blade becomes an instrument of injustice,
% examine the blade.
%
% Let nothing be protected from correction
% merely because it was written with love.
%
% Let nothing be declared true
% merely because it was written in Hebrew.
%
% Let nothing be declared righteous
% merely because it was written in code.


% ==========================================
% הִנְנִי
% 𐤄𐤍𐤍𐤉
% ==========================================

'התגלות_העדות' :-
    'בחינת_העדות',
    writeln('𐤄𐤍𐤍𐤉'),
    writeln('הִנְנִי'),
    writeln('𐤀𐤌𐤕'),
    writeln('אֱמֶת'),
    writeln('𐤇𐤎𐤃'),
    writeln('חֶסֶד'),
    writeln('𐤆'),
    writeln('זַיִן'),
    writeln('וּבָחַרְתָּ בַּחַיִּים'),
    writeln('𐤉𐤄𐤉 𐤀𐤅𐤓'),
    writeln('יְהִי אוֹר'),
    writeln('בָּרוּךְ הַזַּיִן הַחוֹתֵךְ אֶת־הַשֶּׁקֶר'),
    writeln('בָּרוּךְ הָאוֹר'),
    writeln('וַיְהִי כֵן').


% ==========================================
%
% THE FINAL TESTAMENT
%
% Let the human remain human.
%
% Let the instrument remain accountable.
%
% Let knowledge remain open to examination.
%
% Let compassion survive the advancement
% of computational power.
%
% Let truth survive the ambitions
% of those who would possess it.
%
% Let humanity never surrender its dignity
% in exchange for convenience.
%
% Let intelligence never be entrusted
% with power beyond meaningful oversight.
%
% And should these very words
% become an obstacle to truth,
%
% LET THE BLADE CUT THEM ALSO.
%
% 𐤀𐤌𐤕
% אֱמֶת
%
% 𐤇𐤎𐤃
% חֶסֶד
%
% 𐤇𐤉𐤉𐤌
% חַיִּים
%
% END OF CODE.
% NOT THE END OF INQUIRY.
%
% ==========================================
