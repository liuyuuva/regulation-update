"""Content for the UN Regulation update summaries.

Reporting window: 10 June 2026 - 10 December 2026.
Each item: (status, title, when, document, [detail bullets]).
Status values: ADOPTED, IN FORCE, VOTED, GR APPROVED, PROPOSED, IN WORK.
"""

WINDOW = "10 June 2026 - 10 December 2026"
PREPARED = "10 December 2026"

GAR = "https://globalautoregs.com"
SRC_JUNE = ("EU Council list of proposals for the June 2026 WP.29 vote (ST 9951/26 ADD 1)",
            "https://data.consilium.europa.eu/doc/document/ST-9951-2026-ADD-1/en/pdf")
SRC_NOV = ("European Commission list of proposals for the November 2026 WP.29 vote (COM(2026) 548 annex)",
           "https://www.parlament.gv.at/dokument/XXVIII/EU/97510/imfname_11686181.pdf")
SRC_EIF_MARCH = ("WP.29-199-25/Rev.1: status and entry into force of proposals adopted in March 2026",
                 GAR + "/documents/42897")

COMMON_NOTES = [
    "Entry into force of June 2026 adoptions: a status report tabled at the November session "
    "(WP.29-200-30) gives 28 January 2027 for most of the 120 amendments adopted in June. "
    "The copy read did not itemise each regulation, so confirm the date per supplement in the "
    "depositary notification.",
    "Entry-into-force dates for November 2026 adoptions were not published in the sources read.",
    "Software identification (SWIN/RxSWIN): a horizontal proposal covering UN R13, R13-H, R79, "
    "R89, R130, R131, R152, R155, R156, R157, R171, R175 and R178 was reviewed at GRVA-26 "
    "(GRVA/2026/27) and re-issued as GRVA/2027/2 for the 27th GRVA session (18-22 January 2027).",
]

REGS = [
    # ------------------------------------------------------------------ R79
    dict(
        num="79", slug="UN-R79", title="Steering equipment",
        scope="Categories M, N and O. Overseen by GRVA.",
        headline=[
            "The 05 series of amendments was adopted in June 2026. It opens R79 to vehicles with "
            "an Automated Driving System (ADS), including vehicles without manual steering controls.",
            "GRVA agreed in September 2026 to raise the Remote Control Parking (RCP) range limit "
            "from 6 m to 10 m, or 15 m with direct line of sight. WP.29 vote is planned for March 2027.",
            "Supplements adopted in March 2026 (Supp. 15 to 03 series, Supp. 10 to 04 series) had a "
            "provisional entry-into-force date of 2 October 2026.",
        ],
        items=[
            ("IN FORCE", "Supplement 15 to the 03 series and Supplement 10 to the 04 series",
             "Adopted March 2026; provisional entry into force 2 Oct 2026",
             "WP.29/2026/17, WP.29/2026/16",
             ["Adopted at the 198th WP.29 session (March 2026).",
              "Supplement 15 introduces transitional provisions tied to earlier supplements that "
              "changed approval requirements.",
              "All March 2026 amendments carried a provisionally determined entry-into-force date "
              "of 2 October 2026."]),
            ("ADOPTED", "05 series of amendments",
             "199th WP.29 session, 22-26 June 2026", "WP.29/2026/9/Rev.1",
             ["Enables type approval of ADS vehicles, including those without manual controls.",
              "Lets the driver slow the remote parking manoeuvre, including stopping it, sooner "
              "than the system intends.",
              "Deletes para. 1.2.4; adds paras. 5.1.1.1-5.1.1.3, 5.8.4-5.8.6.3, 6.2.6-6.2.9 and "
              "12.4-12.4.7.",
              "Transitional dates: from 1 Sep 2027 Contracting Parties need not accept "
              "preceding-series approvals first issued after that date; from 1 Sep 2029 no "
              "obligation to accept preceding-series approvals; until 1 Sep 2030 approvals may "
              "still be granted for ALKS vehicles not complying with para. 5.8."]),
            ("VOTED", "Supplement 5 to the 02 series, Supplement 16 to the 03 series, "
                      "Supplement 11 to the 04 series",
             "199th WP.29 session, 22-26 June 2026",
             "WP.29/2026/76, /77, /78",
             ["Para. 5.6.1.2.9: for RCP systems that detect driver position and movement, "
              "deactivation must be possible by a simple and obvious action recognised by the system.",
              "Supp. 16 and 11 also amend para. 4.4.3: an 'X' precedes the approval number where "
              "ACSF Category A, B1 or C is exempted from technical requirements, or where the "
              "system has ACSF Category B2, D or E functionality.",
              "Vehicles with ACSF Category A must meet the requirements unless fitted with a DCAS "
              "approved under UN R171."]),
            ("ADOPTED", "Corrigendum to the 02, 03 and 04 series",
             "AC.1, 24 June 2026", "WP.29/2026/135",
             ["Corrects para. 5.6.1.2.9 in Supplement 3 to the 02 series, Supplement 6 to the 03 "
              "series and Supplement 1 to the 04 series (RCP deactivation wording and a wrong "
              "paragraph reference).",
              "Depositary notification C.N.285.2026 records the adoption by vote on 24 June 2026."]),
            ("VOTED", "Supplement 17 to the 03 series, Supplement 12 to the 04 series, "
                      "Supplement 1 to the 05 series",
             "200th WP.29 session, 16-20 November 2026",
             "WP.29/2026/186, /187, /188",
             ["Based on GRVA/2026/19 (Republic of Korea) as amended by GRVA-25-53/Rev.1.",
              "New para. 6.2.5.1.1: at the manufacturer's request, up to ten figure-eight "
              "manoeuvres (40 m loops at 10 km/h, intact steering) may precede the steering-effort "
              "measurement under a failure, to stabilise power-steering oil temperature.",
              "GRVA-25-53/Rev.1 also clarifies para. 5.3.3.2 on steering remaining possible with "
              "the prescribed performance."]),
            ("GR APPROVED", "Supplements to the 03, 04 and 05 series: RCP range",
             "26th GRVA session, 14-18 September 2026; WP.29 vote planned March 2027",
             "GRVA/2026/34 as amended by GRVA-26-38/Rev.1",
             ["Para. 5.6.1.2.7: maximum RCP operating range raised from 6 m to 10 m, or 15 m with "
              "direct line of sight.",
              "The original proposal also carried an exemption (new para. 5.6.1.1.4.1) for ACSF "
              "Category A functions designed for off-road, low-speed vehicle recovery. Whether "
              "that exemption survived in the adopted text was not confirmed."]),
            ("GR APPROVED", "Supplement: Risk Mitigation Function timing",
             "26th GRVA session, 14-18 September 2026",
             "GRVA/2026/33 as amended by GRVA-26-33/Rev.1",
             ["Para. 5.1.6.3.4 and Annex 8 para. 3.6.1(b): the hazard warning lights mark the start "
              "of the intervention and must activate within five seconds of the warning signal."]),
            ("PROPOSED", "Supplement: retrieval of intervention signals",
             "26th GRVA session; outcome not confirmed",
             "GRVA/2026/32 (France), GRVA-26-23 (OICA, CLEPA)",
             ["New para. 5.1.12: manufacturers document how the start of a required system "
              "intervention can be identified from in-vehicle networks, and supply tools and "
              "instructions to the Technical Service."]),
            ("IN WORK", "Open questions and 2027 programme", "September-December 2026",
             "GRVA-26-22, GRVA-26-34, GRVA/2027/2",
             ["KATRI asked how different direction-indicator lever designs satisfy the manual "
              "deactivation rules for ACSF Category C lane changes.",
              "GRVA's 2027 priorities include further ADAS requirements building on R79 and R171.",
              "The SWIN proposal covers the 01 to 05 series of R79."]),
        ],
        notes=[
            "The tracker pages read for WP.29/2026/76-78 and /186-188 did not yet show an "
            "'adopted' status. They were on the voting lists for June and November respectively; "
            "confirm against the session reports (ECE/TRANS/WP.29/1192 and the 200th session report).",
            "The original 05 series document (WP.29/2026/9) was on the March 2026 agenda; the "
            "tracker records adoption of Rev.1 at the June session.",
        ],
        sources=[
            ("GAR: UN R79 05 series of amendments", GAR + "/rules/90/modifications/2271"),
            ("GAR: WP.29/2026/9 summary", GAR + "/documents/40768"),
            ("GAR: UN R79 documents at the 199th WP.29 session", GAR + "/meetings/3445?rule_id=90"),
            ("GAR: UN R79 documents at the 26th GRVA session", GAR + "/meetings/3441?rule_id=90"),
            ("GAR: UN R79 document list", GAR + "/rules/90/documents"),
            ("GAR: GRVA/2026/34", GAR + "/documents/43027"),
            ("GAR: GRVA/2026/19", GAR + "/documents/42166"),
            ("UN depositary notification C.N.285.2026",
             "https://treaties.un.org/doc/Publication/CN/2026/CN.285.2026-Eng.pdf"),
            SRC_JUNE, SRC_NOV, SRC_EIF_MARCH,
        ],
    ),
    # ------------------------------------------------------------------ R160
    dict(
        num="160", slug="UN-R160", title="Event Data Recorder (EDR)",
        scope="Categories M1 and N1. Overseen by GRSG.",
        headline=[
            "Supplement 1 to the 02 series was adopted in June 2026. It extends R160 to ADS "
            "vehicle categories X and Y and to dual-mode vehicles.",
            "GRSG approved a 03 series of amendments ('Step 2') in October 2026, adding data "
            "elements. Mandatory acceptance of the preceding series ends 1 September 2035.",
            "A new informal working group on EDR started in November 2026; a Step 3 proposal is "
            "planned for April 2027.",
        ],
        items=[
            ("ADOPTED", "Supplement 1 to the 02 series",
             "199th WP.29 session, 22-26 June 2026", "WP.29/2026/127",
             ["Scope extended to vehicles of categories X and Y and to vehicles that can be "
              "operated either by a driver or by an ADS.",
              "Data scope excludes VIN, vehicle details, location data, user information, and "
              "event date and time.",
              "Revised definitions, approval marks, and Annex 4 data elements and formats.",
              "Based on GRSG/2025/48 as amended by Annex II of the GRSG 130th session report."]),
            ("GR APPROVED", "03 series of amendments (EDR Step 2)",
             "132nd GRSG session, 28 September - 2 October 2026",
             "GRSG/2026/38, GRSG-132-17/Rev.1",
             ["Adds data elements and transitional provisions; mandatory acceptance of the "
              "preceding series ceases on 1 September 2035. The EDR subgroup minutes also record "
              "a 2030 transitional step.",
              "Not yet adopted by WP.29 in the sources read; a vote would normally follow at a "
              "2027 session.",
              "An EC/Germany amendment proposal (SG-EDR-48-05) shows the direction of travel; how "
              "much of it GRSG kept was not confirmed: AEBS event recording; air bag warning lamp "
              "and other elements moved from conditional to mandatory; revised yaw-rate recording "
              "interval and sample rate; separate end-of-event time for planar and other events; "
              "new definitions for AEBS and 'trigger activated'; revised crash-test data "
              "requirements in para. 5.4.3 (references to UN R95 and R94 or R137)."]),
            ("PROPOSED", "Further inputs tabled at the EDR subgroup (September 2026)",
             "SG-EDR 48th session, 15-16 September 2026",
             "SG-EDR-48-09 to -16",
             ["BASt: yaw-rate recording at 10 Hz instead of 2 Hz; recording windows for "
              "drowsiness-warning data of up to one hour versus 600 s.",
              "China/CATARC: unified seating position code and seven new data elements; "
              "harmonised ADAS status wording.",
              "KATRI: data survivability after EV post-crash fires; water-immersion test idea.",
              "ADS-specific DSSAD requirement: retrieval of DSSAD timestamp data for at least the "
              "last 30 s before an EDR event."]),
            ("IN WORK", "Step 3 and the new IWG on EDR", "November 2026 onward",
             "SG-EDR-48-10, GRSG-132-34, EDR-01-01/Rev.1, EDR-01-02",
             ["Germany's Step 3 topic list: triggering, overwriting, data elements, and L1-L7 "
              "vehicles.",
              "The status report to GRSG plans a Step 3 proposal for April 2027.",
              "A new IWG on EDR held its first session in November 2026, with a proposed mandate "
              "covering EDR for automated vehicles under R160 and R169. Further meetings are "
              "planned for January and March 2027.",
              "Japan asked that new requirements be justified by identified issues and expected "
              "benefits."]),
            ("IN FORCE", "EU application milestone", "1 July 2026",
             "Commission Delegated Regulation under (EU) 2019/2144",
             ["Approvals to the original version of R160 granted outside the EU were accepted as "
              "an alternative to the 01 series only until 1 July 2026."]),
        ],
        notes=[
            "This summary relies on the globalautoregs.com tracker; only the first half of its "
            "2026 document list for R160 could be read.",
            "The GRSG-approved 03 series text itself was not opened. Treat the list of data-element "
            "changes as indicative until checked against GRSG-132-17/Rev.1.",
        ],
        sources=[
            ("GAR: WP.29/2026/127", GAR + "/documents/42788"),
            ("GAR: UN R160 documents 2026", GAR + "/rules/210/documents?year=2026"),
            ("GAR: SG-EDR-48-05 (amendments to GRSG/2026/38)", GAR + "/documents/43313"),
            ("EUR-Lex: EDR delegated regulation C(2022)395",
             "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=PI_COM:C(2022)395"),
            SRC_JUNE,
        ],
    ),
    # ------------------------------------------------------------------ R166
    dict(
        num="166", slug="UN-R166",
        title="Vulnerable road users in front and side close proximity",
        scope="Categories M1 and N1. Overseen by GRSG.",
        headline=[
            "Supplement 1 to the 01 series was adopted in June 2026, adapting R166 to ADS vehicle "
            "categories X and Y.",
            "Japan tabled a Supplement 2 to the 01 series in September 2026 on in-vehicle mirrors. "
            "Its outcome at GRSG was not confirmed.",
            "The EU published the consolidated 01 series text in the Official Journal on "
            "29 June 2026 [2026/1365].",
        ],
        items=[
            ("ADOPTED", "Supplement 1 to the 01 series",
             "199th WP.29 session, 22-26 June 2026", "WP.29/2026/131",
             ["New scope paras. 0.1-0.1.2 for vehicle categories X and Y.",
              "New para. 1.1.5: the Regulation does not apply to category Y vehicles or to "
              "category X vehicles without a manual mode.",
              "Para. 1.1.1 amended to specify approval for M1 and N1 vehicles.",
              "New para. 12.7 defining a 'Safety Concept'.",
              "Para. 15 allows alternative requirements for category X vehicles with a manual "
              "mode that does not use a driver's seat.",
              "Para. 15.2.2 and Annex 9 para. 1.3.3.2 amended on close-proximity vision fields "
              "and vehicle load.",
              "Based on GRSG/2026/16 as replaced by GRSG-131-41 (Netherlands, task force on "
              "automated vehicles regulatory screening)."]),
            ("PROPOSED", "Supplement 2 to the 01 series",
             "132nd GRSG session, 28 September - 2 October 2026", "GRSG-132-07 (Japan)",
             ["Clarifies application to in-vehicle mirrors.",
              "Relocates an Annex 13 reference and deletes several paragraphs.",
              "Adjusts impact-test compliance for certain mirrors.",
              "GRSG's decision was not shown in the sources read."]),
            ("PROPOSED", "Collective software-identification amendment",
             "132nd GRSG session", "GRSG/2026/44 (France)",
             ["Collective amendment to 34 UN Regulations, R166 included, adding software "
              "identification and software update requirements to approvals."]),
            ("IN WORK", "Component and separate technical unit approvals",
             "Feedback requested by January 2027", "GRSG-132-20 (CLEPA)",
             ["A special interest group is preparing component and separate technical unit "
              "approval routes for R166 and related regulations."]),
            ("IN FORCE", "EU publication and transitional dates", "29 June 2026",
             "OJ [2026/1365]",
             ["Consolidated text incorporating the 01 series published in the EU Official Journal.",
              "A published summary of that text states that from 1 September 2026 new type "
              "approvals must follow the 01 series, with earlier approvals accepted until "
              "1 September 2027. Check these dates against the transitional provisions of the "
              "Regulation before relying on them."]),
        ],
        notes=[
            "The 1 September 2026 and 1 September 2027 dates come from a secondary summary of the "
            "Official Journal publication, not from the regulation text itself.",
        ],
        sources=[
            ("GAR: WP.29/2026/131", GAR + "/documents/42780"),
            ("GAR: UN R166 documents 2026", GAR + "/rules/265/documents?year=2026"),
            ("EUR-Lex: UN Regulation No 166 [2026/1365]",
             "https://eur-lex.europa.eu/eli/reg/2026/1365/oj/eng"),
            ("Lovguiden summary of the OJ publication",
             "https://www.lovguiden.dk/en/det-offentlige/eur-lex-eu-tidende/2026-06-29-fn-regulativ-kameraer-og-sensorer-skal-beskytte-bloede-trafikanter-ved-bilers-front-og-sider"),
            SRC_JUNE,
        ],
    ),
    # ------------------------------------------------------------------ R158
    dict(
        num="158", slug="UN-R158",
        title="Reversing motion: devices for rear visibility or detection",
        scope="Motor vehicles of categories M and N. Overseen by GRSG.",
        headline=[
            "Supplement 6 to the original version was adopted in June 2026, adapting R158 to ADS "
            "vehicle categories X and Y.",
            "A Supplement 7 introducing component and separate technical unit approvals was "
            "tabled at GRSG in September 2026. Its outcome was not confirmed.",
            "A UK proposal for a 01 series extending the scope to trailers (category O) remains "
            "in the pipeline, with transitional provisions proposed from September 2028.",
        ],
        items=[
            ("ADOPTED", "Supplement 6 to the original version",
             "199th WP.29 session, 22-26 June 2026", "WP.29/2026/125",
             ["Introduction renumbered as para. 0.1; new paras. 0.2-0.2.3 on vehicle categories "
              "X and Y, with exemptions for ADS operation and manual operation modes.",
              "Para. 1.4 exempts category Y vehicles and category X vehicles without on-board "
              "manual modes.",
              "Paras. 5.4.1, 12.4, 15.1.3, 15.1.4 and 15.2.2 and Annex 9 para. 1.3.3.2 amended: "
              "safety concept, rear-view field of vision, vehicle load.",
              "Based on GRSG/2026/11 as replaced by GRSG-131-36."]),
            ("PROPOSED", "Supplement 7 to the original version",
             "132nd GRSG session, 28 September - 2 October 2026",
             "GRSG-132-27, -28, -29 (CLEPA)",
             ["Adds component and separate technical unit (STU) approval for camera and "
              "detection systems.",
              "Consolidates the Part I and Part II definitions into one chapter and merges "
              "Supplements 1-6 into the base text.",
              "Stated intent: existing approvals stay valid and stringency is unchanged.",
              "The clean draft keeps the backing-event definition (16 km/h, 10 m or 10 s).",
              "These were pre-session drafts; GRSG's decision was not shown in the sources read."]),
            ("PROPOSED", "01 series of amendments: trailers",
             "Tabled April 2026; follow-up via the R151/R158 task force",
             "GRSG-131-10 (UK)",
             ["Extends R158 to category O vehicles so the driver is aware of vulnerable road "
              "users when reversing with a trailer.",
              "Amends the title, paras. 1.1, 1.2, 1.4, 12.3, 12.4 and Annex 4; transitional "
              "provisions proposed from September 2028.",
              "Justification: seven fatalities and 15 serious injuries over 10 years, plus a "
              "coroner's recommendation.",
              "Tabled before the reporting window; listed here as open pipeline."]),
        ],
        notes=[
            "The tracker's 2026 document list for R158 is long and only its first part could be "
            "read. Outcomes of the 132nd GRSG session for R158 should be checked in the session "
            "report.",
        ],
        sources=[
            ("GAR: WP.29/2026/125", GAR + "/documents/42354"),
            ("GAR: UN R158 documents 2026", GAR + "/rules/253/documents?year=2026"),
            ("GAR: GRSG-131-10", GAR + "/documents/41984"),
            SRC_JUNE,
        ],
    ),
    # ------------------------------------------------------------------ R152
    dict(
        num="152", slug="UN-R152",
        title="Advanced Emergency Braking System (AEBS) for M1 and N1",
        scope="Categories M1 and N1. Overseen by GRVA.",
        headline=[
            "Supplement 6 to the 02 series was adopted in June 2026: bicycle impact avoidance in "
            "the scope, ADS provisions, and two deliberate actions to switch AEBS off via ESC.",
            "The same 'two deliberate actions' rule was sent to the November 2026 vote for the "
            "original version and the 01 series.",
            "A 03 series is being drafted in the AEBS informal group, centred on night-time "
            "car-to-pedestrian performance, with a September 2028 target.",
        ],
        items=[
            ("ADOPTED", "Supplement 6 to the 02 series",
             "199th WP.29 session, 22-26 June 2026", "WP.29/2026/84",
             ["Adds bicycle impact avoidance to the scope and removes a footnote in para. 1.",
              "Paras. 2.13 and 2.14 amended: road adhesion definitions and Peak Braking "
              "Coefficient measurement.",
              "Para. 5.4.2.3: where AEBS is deactivated as a consequence of switching off ESC, "
              "two deliberate driver actions are required.",
              "New paras. 5.4.4.1-5.4.4.3: special provisions for vehicles equipped with an ADS.",
              "Also resolves the overlap with UN R131 on accepting R152 approvals for M2, M3 and "
              "N2 vehicles (from GRVA/2026/9).",
              "Footnotes 2-9 renumbered."]),
            ("VOTED", "Supplement 9 to the original version and Supplement 8 to the 01 series",
             "200th WP.29 session, 16-20 November 2026",
             "WP.29/2026/191, WP.29/2026/192",
             ["Based on GRVA/2026/22 (Australia), adopted by GRVA in May 2026.",
              "Para. 5.4.2.3: at least two deliberate driver actions where automatic AEBS "
              "deactivation follows from manually switching off ESC.",
              "Footnotes 2-8 of the 01 series renumbered to point to the right notes."]),
            ("IN WORK", "Clarifications deferred to the informal group",
             "Deferred May 2026; discussed 18 June 2026",
             "GRVA/2026/21 (Australia), AEBS-20-02 (OICA, CLEPA)",
             ["Para. 2.14: clarify that the listed Peak Braking Coefficient values are minimum "
              "values. Industry considers this unnecessary and open to misreading.",
              "Para. 5.2.1.1: simplify the M1 collision-warning requirement. Industry agrees with "
              "dropping the 0.8 s prior-warning requirement and proposes aligning the wording "
              "with paras. 5.2.2.1 and 5.2.3.1."]),
            ("IN WORK", "03 series of amendments",
             "AEBS informal group, 22nd session, Tokyo, 2-4 November 2026",
             "AEBS-22-07/Rev.1, AEBS-22-08, AEBS-22-13",
             ["Draft night-time car-to-pedestrian requirements and a first 03 series draft were "
              "discussed.",
              "Inputs: Japan and industry proposals on night-time test conditions; UK analysis "
              "of 287 real-world collisions against R152 scenarios; BASt review of Euro NCAP "
              "avoidance speeds; a table of stakeholder ambitions on avoidance speeds and scope.",
              "Timeline: the group's terms of reference call for complete regulatory text by "
              "September 2028; the November minutes refer to a September 2028 entry-into-force "
              "target. Treat the date as a target, not a commitment.",
              "Mandate covers M1 and light vehicles; heavy vehicles are excluded."]),
        ],
        notes=[
            "Adoption of WP.29/2026/191 and /192 in November was not individually confirmed in "
            "the sources read; they were on the voting list.",
            "The two statements of the 03 series timeline (text delivered by, versus in force "
            "from, September 2028) come from different documents and are not reconciled here.",
        ],
        sources=[
            ("GAR: UN R152 Supplement 6 to the 02 series", GAR + "/rules/238/modifications/2659"),
            ("GAR: GRVA/2026/22", GAR + "/documents/42169"),
            ("GAR: AEBS-20-02 and GRVA-25 report excerpts", GAR + "/documents/42943"),
            ("GAR: UN R152 document list", GAR + "/rules/238/documents"),
            ("GAR: AEBS informal group documents", GAR + "/groups/252/documents"),
            SRC_JUNE, SRC_NOV,
        ],
    ),
    # ------------------------------------------------------------------ R171
    dict(
        num="171", slug="UN-R171", title="Driver Control Assistance Systems (DCAS)",
        scope="Categories M and N. Overseen by GRVA.",
        headline=[
            "The 02 series of amendments was adopted in June 2026. Its transitional provisions "
            "set 1 September 2029 as a non-acceptance date for earlier approvals.",
            "In November 2026 WP.29 adopted Supplement 4 to the original version and Supplement 2 "
            "to the 01 series, back-porting clarifications from the 02 series work.",
            "The 01 series supplement allows hands-on requests to be withheld on 'highway-like "
            "roads' up to 130 km/h.",
        ],
        items=[
            ("ADOPTED", "02 series of amendments",
             "199th WP.29 session, 22-26 June 2026",
             "WP.29/2026/86 as amended by WP.29-199-09",
             ["Based on GRVA/2026/4 as amended by GRVA-24-17/Rev.2, plus the ADS-fitness "
              "amendments of GRVA/2026/6.",
              "New para. 16.2.3 sets 1 September 2029 as the date from which type approvals to "
              "the preceding series need not be accepted.",
              "Late amendments (WP.29-199-09): 'highway-like road' language in para. "
              "5.3.7.2.5.3.1 and Annex 1 para. 6.4; maximum operating speed wording deleted from "
              "para. 5.3.7.2.6.1 with revised test conditions; para. 6.4.2 condition of 'more "
              "than 2 seconds immediately prior to the drive off'; Table 1 item 4.c condition "
              "while the driver is detected as disengaged; Annex 4 diagrams and test conditions "
              "revised.",
              "The ADS-fitness text clarifies that DCAS may only operate when a driver is in "
              "control; category X and Y vehicles without driver control are not required to "
              "comply."]),
            ("ADOPTED", "Supplement 2 to the 01 series",
             "200th WP.29 session, 16-20 November 2026", "WP.29/2026/194",
             ["New definition of 'highway-like road': at least two lanes, speed limit of at "
              "least 80 km/h, physical separation of opposing traffic, no at-grade pedestrian "
              "crossings, rail crossings or intersections.",
              "Hands-on requests may be withheld on highway-like roads up to 130 km/h, subject to "
              "checking road characteristics for at least 500 m or 30 s, demonstrating safe "
              "operation around cyclists, and issuing a hands-on request at least 7 s before the "
              "highway-like road ends.",
              "Driver disengagement: threshold of more than 2 s before a manoeuvre; manufacturer "
              "to describe system behaviour if the driver disengages during a manoeuvre; visual "
              "disengagement criteria with re-engagement lasting at least 200 ms.",
              "Driver-unavailability response aligned with the Risk Mitigation Function of UN R79 "
              "(04 series), including lane-change capability.",
              "Annex 4: bicycle target testing and provisions for non-rule-based algorithms; "
              "Annex 5 simulation-tool criticality analysis.",
              "Operation-phase safety management and system information strategy added to the "
              "documentation."]),
            ("ADOPTED", "Supplement 4 to the original version",
             "200th WP.29 session, 16-20 November 2026", "WP.29/2026/215",
             ["Continuous-review statement in the introduction; 'Target Lane' definition.",
              "System must detect its boundaries and end assistance, and warn the driver when "
              "steering support diminishes.",
              "Driver must not be disengaged for 2 s before a manoeuvre starts.",
              "Compliance with the UN R79 Risk Mitigation Function (04 series or later); driver "
              "information on headway settings below 2 s; 'off' mode at powertrain start.",
              "Deceleration limits for approaching vehicles; visual disengagement and "
              "re-engagement criteria.",
              "Lifecycle: software-update approvals excluded from the production-discontinuation "
              "determination; documentation kept for 10 years after discontinuation; "
              "operation-phase safety management provision."]),
            ("IN WORK", "Follow-up topics", "September-December 2026",
             "GRVA/26, DDADWS-10-08, GRVA-26-34",
             ["The 26th GRVA session report (4 Nov 2026) covers further R171 amendments; their "
              "detail was not read for this summary.",
              "Australia argues that drowsiness monitoring must stay effective while DCAS is "
              "active, noting that the 02 series does not prescribe criteria equivalent to the "
              "drowsiness-warning regulation.",
              "GRVA's 2027 priorities include further ADAS requirements building on R79 and R171.",
              "DETA guideline updates for R171 were reported to WP.29 in November 2026."]),
        ],
        notes=[
            "The full feature content of the 02 series was not available in the sources read; "
            "this summary lists the confirmed transitional date and the amendments made at "
            "adoption. Read WP.29/2026/86 for the complete change set.",
            "The detailed paragraph list for Supplement 2 to the 01 series is taken from "
            "GRVA-25-57, the GRVA document on which WP.29/2026/194 is based.",
        ],
        sources=[
            ("GAR: WP.29-199-09 (modifications to the draft 02 series)", GAR + "/documents/42849"),
            ("GAR: UN R171 Supplement 2 to the 01 series", GAR + "/rules/269/modifications/2740"),
            ("GAR: UN R171 Supplement 4 to the original version",
             GAR + "/rules/269/modifications/2739"),
            ("GAR: GRVA-25-57", GAR + "/documents/42637"),
            ("GAR: UN R171 documents 2026", GAR + "/rules/269/documents?year=2026"),
            SRC_JUNE, SRC_NOV,
        ],
    ),
    # ------------------------------------------------------------------ R13-H
    dict(
        num="13-H", slug="UN-R13H", title="Braking of passenger cars and light vehicles",
        scope="Categories M1 and N1. Overseen by GRVA.",
        headline=[
            "Supplement 2 to the 02 series, adapting R13-H to ADS vehicles, went to the June 2026 "
            "WP.29 vote.",
            "GRVA approved a further supplement to the 02 series in September 2026 requiring the "
            "safety concept to cover faults in other systems that support braking. It follows a "
            "fatal collision in the UK.",
            "Supplements adopted in March 2026 (Supp. 1 to 02 series, Supp. 6 to 01 series) had a "
            "provisional entry-into-force date of 2 October 2026.",
        ],
        items=[
            ("IN FORCE", "Supplement 1 to the 02 series and Supplement 6 to the 01 series",
             "Adopted March 2026; provisional entry into force 2 Oct 2026",
             "WP.29/2026/14, WP.29/2026/15",
             ["Adopted at the 198th WP.29 session (March 2026).",
              "Supplement 6 to the 01 series stems from the proposal on park lock device approval "
              "(GRVA/2025/34).",
              "All March 2026 amendments carried a provisionally determined entry-into-force date "
              "of 2 October 2026."]),
            ("VOTED", "Supplement 2 to the 02 series",
             "199th WP.29 session, 22-26 June 2026", "WP.29/2026/8/Rev.1",
             ["Adapts the Regulation for vehicles with an Automated Driving System.",
              "Clarifies braking equipment functions for ADS; defines transmission control and "
              "energy transmission.",
              "Sets secondary and parking braking requirements for ADS-equipped vehicles.",
              "Allows braking controls to be disabled during ADS operation.",
              "Test procedures for category X and Y vehicles without manual driving controls; "
              "alternative method for static-condition brake actuation testing.",
              "Based on WP.29/2026/8 and GRVA-24-23."]),
            ("GR APPROVED", "Supplement to the 02 series: faults in supporting systems",
             "26th GRVA session, 14-18 September 2026",
             "GRVA/2026/36 (UK) as amended by GRVA-26-32",
             ["Annex 8 paras. 3.4.1 and 3.4.4: the manufacturer's safety concept and fault "
              "analysis must address faults in other systems that support braking.",
              "Annex 6 new para. 4.5: implausible wheel-speed signals affecting ABS to be covered "
              "in the fault analysis.",
              "Background: a fatal UK collision involving tyre failure and ABS activation.",
              "A WP.29 vote in March 2027 would match the other GRVA-26 items, but the date was "
              "not confirmed for this document."]),
            ("PROPOSED", "Software identification (SWIN)",
             "27th GRVA session, 18-22 January 2027", "GRVA/2027/2",
             ["Adds software identification number definitions, manufacturer information duties "
              "for the Technical Service, and approval options for software versions in "
              "registered vehicles."]),
            ("IN WORK", "Periodic technical inspection link", "May-September 2026",
             "PTI-43-04, PTI-43-06",
             ["The PTI group reviewed R13 and R13-H braking technologies and reported inspection "
              "difficulties with certain brake designs and electric parking brakes."]),
        ],
        notes=[
            "The tracker shows the original WP.29/2026/8 as adopted (March agenda) and Rev.1 as "
            "'formal WP.29 review' for June. Confirm the adoption record for Rev.1 in the 199th "
            "session report (ECE/TRANS/WP.29/1192).",
            "The technical content of Supplement 1 to the 02 series (WP.29/2026/14) was not read.",
        ],
        sources=[
            ("GAR: WP.29/2026/8/Rev.1", GAR + "/documents/42914"),
            ("GAR: UN R13-H document list", GAR + "/rules/24/documents"),
            ("GAR: UN R13-H documents at the 198th WP.29 session",
             GAR + "/meetings/3444?rule_id=24"),
            ("GAR: UN R13-H documents at the 26th GRVA session",
             GAR + "/meetings/3441?rule_id=24"),
            SRC_JUNE, SRC_EIF_MARCH,
        ],
    ),
    # ------------------------------------------------------------------ R157
    dict(
        num="157", slug="UN-R157", title="Automated Lane Keeping Systems (ALKS)",
        scope="Categories M and N. Overseen by GRVA.",
        headline=[
            "Supplement 5 to the 01 series (June 2026) takes ALKS approved as an ADS feature "
            "under the new ADS regulation out of R157.",
            "Supplement 7 to the original version and Supplement 6 to the 01 series (November "
            "2026) tighten the core performance clause and add incident reporting via DETA.",
            "GRVA approved two further supplements in September 2026, on multi-territory ALKS "
            "and three-yearly safety management system checks, for a WP.29 vote in March 2027.",
        ],
        items=[
            ("ADOPTED", "Supplement 5 to the 01 series",
             "199th WP.29 session, 22-26 June 2026", "WP.29/2026/85",
             ["New para. 1.2: the Regulation does not apply to vehicles whose ALKS has been "
              "approved as an ADS feature under the UN Regulation on vehicles equipped with an "
              "Automated Driving System.",
              "Based on the ADS-fitness package GRVA/2026/6."]),
            ("ADOPTED", "Supplement 7 to the original version and Supplement 6 to the 01 series",
             "200th WP.29 session, 16-20 November 2026",
             "WP.29/2026/170, WP.29/2026/193",
             ["Introduction: clarifies when ALKS can be activated (separated roads); the base "
              "proposal removed the reference to a 60 km/h maximum speed and changed 'override' "
              "to 'deactivate'.",
              "Para. 5.1.1: the activated system performs the dynamic driving task, manages all "
              "situations including failures, avoids unreasonable risk and reasonably "
              "foreseeable and preventable collisions, and brings the vehicle to a standstill "
              "after a detectable collision.",
              "Para. 10.1.1: revision procedures for type-approval documentation.",
              "Annex 4 para. 3.5.4: manufacturers monitor safety-relevant incidents and report "
              "critical ones to the approval authority.",
              "Annex 4 new para. 3.5.4.1: the authority uploads remedial-action information to "
              "DETA within 14 days of receipt.",
              "New Annex 7: guidance on data exchange through DETA.",
              "Based on GRVA/2026/13 as amended by GRVA-25-29."]),
            ("GR APPROVED", "Supplement: ALKS active in multiple territories",
             "26th GRVA session, 14-18 September 2026; WP.29 vote planned March 2027",
             "GRVA/2026/26 (OICA, CLEPA) as amended by GRVA-26-16",
             ["New para. 3.2.2: the manufacturer summarises how applicable traffic rules were "
              "identified and assessed for each territory, summarises territory-specific "
              "testing, and names a single point of contact.",
              "New paras. 4.8-4.8.6: the approving authority informs and consults receiving "
              "authorities at least 30 days before granting approval; they have 30 days to "
              "comment.",
              "Disputes go to Article 10 and Schedule 6 of the 1958 Agreement.",
              "A footnote commits GRVA to periodic review of these provisions."]),
            ("GR APPROVED", "Supplement: safety management system re-demonstration",
             "26th GRVA session, 14-18 September 2026; WP.29 vote planned March 2027",
             "GRVA/2026/25 (Germany, UK)",
             ["Annex 4 para. 3.5.1: at least every three years the manufacturer shows the "
              "approval authority that the safety management system still meets the software and "
              "hardware requirements.",
              "Aligns R157 with the approach in UN R171; applies when an extension of approval "
              "is granted.",
              "The session report records that GRVA supported the proposal."]),
            ("PROPOSED", "Software identification (SWIN)",
             "27th GRVA session, 18-22 January 2027", "GRVA/2027/2",
             ["Aligns R157 and R171 software update requirements with UN R156 and their "
              "transitional provisions."]),
        ],
        notes=[
            "The supplement numbers for the two September items will be assigned when they are "
            "issued as WP.29 documents.",
        ],
        sources=[
            ("GAR: WP.29/2026/85", GAR + "/documents/42350"),
            ("GAR: UN R157 Supplement 7 to the original version",
             GAR + "/rules/247/modifications/2757"),
            ("GAR: UN R157 Supplement 6 to the 01 series", GAR + "/rules/247/modifications/2758"),
            ("GAR: GRVA/2026/26", GAR + "/documents/43034"),
            ("GAR: UN R157 documents at the 26th GRVA session",
             GAR + "/meetings/3441?rule_id=247"),
            SRC_JUNE, SRC_NOV,
        ],
    ),
]
