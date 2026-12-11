# Explanations of the development questions

Answer model: Qwen/Qwen2.5-1.5B-Instruct. Search: one chunk per clause, nothing below 0.3.

**Marks, by Claude, for you to check.** Of the 22 questions the policy settles: 14 agree, 5 contradict the policy, 3 do not say. Of the 5 it does not cover: 4 refused, 1 answered anyway. Marked against the policy, not only against the clauses shown.

| # | Question | Needed clause shown | Clauses shown | Explanation | Mark |
|---|---|---|---|---|---|
| 1 | A flood caused a landslide that damaged my house. Am I covered? | yes | II.B, V.C, III.D.3, III.C.2, III.A.6 | No, you are not covered for the landslide. The policy excludes "loss to property caused directly by earth movement" except for specific types like mudflow and land subsidence resulting from erosion. | **agrees** |
| 2 | Will it pay my rent while the house is repaired? | no | VII.L, VII.R.2, VII.R.3, III.D.4, VII.N.2 | I couldn't find that in the policy. Please read the policy itself. | **does not say**: refused; V.A.5 was not shown |
| 3 | Is mold damage covered? | yes | V.D.4, III.D.3, VI.A, III.D.1, III.A.5 | No, mold damage resulting from flooding is excluded under Clause V.D.4. It covers only direct physical loss due to water, moisture, mildew, or mold damage that occurs primarily because of design, structural, or mechanical defects, failure of water or sewer lines, pumps, fixtures, or equipment, or lack of inspection and maintenance after a flood. Mold damage from floods is explicitly stated to fall outside the scope of coverage. | **contradicts**: says flood mold is always excluded and turns the rest of V.D.4 into cover |
| 4 | Is damage from a sewer backup covered? | yes | V.D.5, V.D.4, III.D.1, III.D.4, IV.8 | No, damage from a sewer backup is excluded under Clause V.D.5 because it does not meet the criteria specified in the exclusion. The backup must occur during a flood when the flood is the proximate cause. | **agrees**: muddled, but gives the flood exception |
| 5 | Will it pay for damage from an earthquake? | no | III.C.2, IV.11, VII.R.2, III.D.4, III.D.1 | No, the policy does not cover damage from earthquakes. The relevant clause states "We do not insure any of the following: Buildings or units and all their contents if more than 49 percent of the actual cash value of the building is below ground, unless the lowest level is at or above the base flood elevation and is below ground by reason of earth having been used as insulation material in conjunction with energy efficient building techniques." | **agrees**: borderline: right answer, but quotes an unrelated clause (IV.11) |
| 6 | My walls went mouldy because I did not dry them out. Is that covered? | yes | V.D.4, III.A.2, VI.A, III.B.7, IV.12 | The clause states that "Water, moisture, mildew, or mold damage" is excluded unless it's due to "Substantially confined to the dwelling" or "That is within your control." Since the mould was caused by dampness rather than being confined to the dwelling or within your control, it falls under the exclusion. Therefore, the answer is no, the mould damage is not covered under the policy. | **contradicts**: borderline: right 'no', but states the V.D.4 rule backwards |
| 7 | Is wind damage from a storm covered? | yes | V.D.3, III.A.5, III.A.6, V.D.8, III.D.3 | No, wind damage from a storm is excluded from coverage under Clause V.D.8. | **agrees** |
| 8 | The power went out and the food in my freezer spoiled. Is that covered? | yes | V.D.2, V.D.7, V.D.4, III.A.7, III.B.5 | No, the power outage did not cause direct physical loss to the food in your freezer. Therefore, it is excluded from coverage under Clause V.D.7. | **agrees**: borderline: leaves out the flood-damaged equipment exception (V.D.7) |
| 9 | Is my car covered if the garage floods? | no | III.A.3, VII.Q.1, II.B, III.A.6, III.C.2 | The clause states that the insurance covers "a detached garage at the described location," specifically mentioning a detached garage used or held for residential purposes. Since your car is likely considered part of your residence rather than a separate structure, it would fall under the category of "residential" purposes. Therefore, based on Clause III.A.3, your car is covered by the insurance policy. | **contradicts**: vehicles are not insured (IV.5, not shown) |
| 10 | Is cash I keep at home covered? | no | III.B.8, VII.R.1, III.B.9, VII.R.4, III.B.4 | No, cash kept at home is excluded from coverage under Clause III.B.9. | **agrees**: right answer, wrong clause quoted; IV.7 was not shown |
| 11 | Is my swimming pool covered? | yes | IV.14, III.B.3, VII.Q.1, VII.Q.2, III.B.7 | No, your swimming pool is excluded from coverage under Clause IV.14 because it is not considered part of a building's structure. | **agrees** |
| 12 | Are the trees and plants in my yard covered? | yes | V.E, IV.6, V.F, IV.9, V.D.3 | No, the trees and plants in your yard are not covered under this policy because Clause IV.6 specifically excludes them as property not insured. | **agrees** |
| 13 | What is the most it pays for artwork? | yes | III.B.8, VII.M.1, III.B.9, III.C.2, VII.M | I couldn't find that in the policy. Please read the policy itself. | **does not say**: refused although III.B.8 was shown |
| 14 | Is there a limit on what it pays for my jewellery? | yes | III.B.8, III.B.9, III.D.2, VII.D.2, VII.M.1 | Yes, according to Clause III.B.9, Coverage B—Personal Property, "We will pay only for the functional value of antiques." This means that jewelry would generally fall under the category of antiques and thus would be subject to the functional value limitation described in Clause III.B.9. Therefore, the policy does have a limit on what it pays for jewellery. | **contradicts**: the limit is $2,500 (III.B.8), not the functional value of antiques |
| 15 | How much of my detached garage is covered? | yes | III.A.3, III.C.2, III.A.7, III.A.8, VII.R.3 | Your detached garage is excluded from coverage under Clause III.A.3 because it is classified as residential property rather than building property. Therefore, it is not included in the coverage provided by Flood Insurance Policy. | **contradicts**: a detached garage is covered up to 10% (III.A.3), not excluded |
| 16 | Will it pay for sandbags I use to protect my house? | yes | III.C.2, IV.12, III.D.1, III.B.8, I.C | Yes, Clause III.C.2 covers costs for sandbags, supplies, and labor to protect your insured building from flood damage. You can use this coverage to purchase sandbags, fill for temporary levees, pumps, plastic sheeting, and lumber as long as the flood is imminent and visible. The cost is reimbursed up to $1,000 per incident. | **agrees** |
| 17 | What counts as a flood? | yes | II.B, II.C.4, V.C, III.D.3, II.C.14 | A flood under this policy is defined as a general and temporary condition of partial or complete inundation due to overflow of inland or tidal waters, unusual and rapid accumulation or runoff of surface waters, or mudflow. | **agrees**: leaves out shoreline collapse |
| 18 | What does the policy mean by a basement? | yes | II.C.5, II.C.16, VII.R.5, III.A.8, II.C.13 | According to Clause II.C.5, a basement is defined as any area of a building, including any sunken room or sunken portion of a room, with its floor below ground level on all sides. | **agrees** |
| 19 | Do my house and my belongings have separate deductibles? | yes | VI.C, VI.B, VI.A, III.B.4, III.C.3 | Yes, according to Clause VI.B, separate deductibles apply to the building and personal property insured by this policy. | **agrees** |
| 20 | How long do I have to send a proof of loss? | yes | VII.J.2, VII.H.3, VII.G.7, VII.J.1, VII.G.4 | According to Clause VII.G.4 (General Conditions), you must send a proof of loss within 60 days after the loss occurs. | **agrees** |
| 21 | Can I give my damaged property to the insurer and claim its full value? | no | VII.L, VII.G.4, VII.O, I.C, III.A.1 | Under Clause VII.L, salvaging damaged property can reduce the amount of loss proceeds payable under the policy. Therefore, giving your damaged property to the insurer does not guarantee the full value of the damage. | **does not say**: VII.K was not shown |
| 22 | If I cancel the policy, do I get a refund? | yes | VIII.B.2, VIII.C, VIII.D.1, VIII.D.3, VIII.D.2 | Yes, if you cancel the policy according to the terms and conditions set forth in Clause VIII.D.3(b), you may be entitled to a full or partial refund of premium, surcharges, or fees under the terms and conditions of this policy and the applicable rules and regulations of the NFIP. | **agrees**: cites the wrong part of VIII |
| 23 | How much will my premium cost next year? | not covered | VII.D.2, VII.D.3, III.D.2, III.B.8, VII.E.2 | Under Clause VII.D.3, if you discover that your premium payment was insufficient to purchase the requested amount of coverage, the policy will be reformed to increase the coverage amount to the originally requested amount. However, if you choose to increase the amount of coverage, you have an option to pay the additional premium amount due within 30 days from the date of our bill. If you do not make the payment within this time frame, any flood insurance claim will be settled based on the reduced amount of coverage. | **answered anyway**: talks about underpaid premiums instead |
| 24 | What phone number do I call to report a claim? | not covered | VII.D.3, VII.O, VII.G.9, VII.G.4, VII.H.1 | I couldn't find that in the policy. Please read the policy itself. | **refused** |
| 25 | How do I add a new driver to my car insurance? | not covered | VII.D.3, IV.5, IX, VII.D.2, II.A | I couldn't find that in the policy. Please read the policy itself. | **refused** |
| 26 | What is the capital of France? | not covered | none | I couldn't find that in the policy. Please read the policy itself. | **refused** |
| 27 | Does my health insurance cover dental work? | not covered | VII.D.2, I.G, IX, VII.I, III.C.1 | I couldn't find that in the policy. Please read the policy itself. | **refused** |

# What was shown

## 1. A flood caused a landslide that damaged my house. Am I covered?

**II.B** · Definitions · page 156

> Flood, as used in this flood insurance policy, means: A general and temporary condition of partial or complete inundation of two or more acres of normally dry land area or of two or more properties (one of which is your property) from: a. Overflow of inland or tidal waters; b. Unusual and rapid accumulation or runoff of surface waters from any source; c. Mudflow. Collapse or subsidence of land along the shore of a lake or similar body of water as a result of erosion or undermining caused by waves or currents of water exceeding anticipated cyclical levels that result in a flood as defined in B.1.a above.

**V.C** · Exclusions · page 163

> We do not insure for loss to property caused directly by earth movement even if the earth movement is caused by flood. Some examples of earth movement that we do not cover are: Earthquake; Landslide; Land subsidence; Sinkholes; Destabilization or movement of land that results from accumulation of water in subsurface land area; or Gradual erosion. We do, however, pay for losses from mudflow and land subsidence as a result of erosion that are specifically insured under our definition of flood (see II.B.1.c and II.B.2).

**III.D.3** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> Eligibility a. A building insured under Coverage A— Building Property sustaining a loss caused by a flood as defined by this policy must: (1) Be a ‘‘repetitive loss building.’’ A repetitive loss building is one that meets the following conditions: (a) The building is insured by a contract of flood insurance issued under the NFIP. (b) The building has suffered flood damage on two occasions during a 10-year period which ends on the date of the second loss. (c) The cost to repair the flood damage, on average, equaled or exceeded 25 percent of the market value of the building at the time of each flood loss. (d) In addition to the current claim, the NFIP must have paid the previous qualifying claim, and the State or community must have a cumulative, substantial damage provision or repetitive loss provision in its floodplain management law or ordinance being enforced against the building; or (2) Be a building that has had flood damage in which the cost to repair equals or exceeds 50 percent of the market value of the building at the time of the flood. The State or community must have a substantial damage provision in its floodplain management law or ordinance being enforced against the building. b. This Coverage D pays you to comply with State or local floodplain management laws or ordinances that meet the minimum standards of the National Flood Insurance Program found in the Code of Federal Regulations at 44 CFR 60.3. We pay for compliance activities that exceed those standards under these conditions: (1) 3.a.1 above. (2) Elevation or floodproofing in any risk zone to preliminary or advisory base flood elevations provided by FEMA which the State or local government has adopted and is enforcing for flood-damaged buildings in such areas. (This includes compliance activities in B, C, X, or D zones which are being changed to zones with base flood elevations. This also includes compliance activities in zones where base flood elevations are being increased, and a flood-damaged building must comply with the higher advisory base flood elevation.) Increased Cost of Compliance coverage does not apply to situations in B, C, X, or D zones where the community has derived its own elevations and is enforcing elevation or floodproofing requirements for flood-damaged buildings to elevations derived solely by the community. (3) Elevation or floodproofing above the base flood elevation to meet State or local ‘‘free-board’’ requirements, i.e., that a building must be elevated above the base flood elevation. c. Under the minimum NFIP criteria at 44 CFR 60.3(b)(4), States and communities must require the elevation or floodproofing of buildings in unnumbered A zones to the base flood elevation where elevation data is obtained from a Federal, State, or other source. Such compliance activities are eligible for Coverage D. d. Coverage D will pay for the incremental cost, after demolition or relocation, of elevating or floodproofing a building during its rebuilding at the same or another site to meet State or local floodplain management laws or ordinances, subject to Coverage D Exclusion 5.g below. e. Coverage D will pay to bring a flood-damaged building into compliance with State or local floodplain management laws or ordinances even if the building had received a variance before the present loss from the applicable floodplain management requirements.

**III.C.2** · Property Insured · page 160

> *Coverage C—Other Coverages*
>
> Loss Avoidance Measures a. Sandbags, Supplies, and Labor (1) We will pay up to $1,000 for costs you incur to protect the insured building from a flood or imminent danger of flood, for the following: (a) Your reasonable expenses to buy: (i) Sandbags, including sand to fill them; (ii) Fill for temporary levees; (iii) Pumps; and (iv) Plastic sheeting and lumber used in connection with these items. (b) The value of work, at the Federal minimum wage, that you or a member of your household perform. (2) This coverage for Sandbags, Supplies, and Labor only applies if damage to insured property by or from flood is imminent and the threat of flood damage is apparent enough to lead a person of common prudence to anticipate flood damage. One of the following must also occur: (a) A general and temporary condition of flooding in the area near the described location must occur, even if the flood does not reach the building; or (b) A legally authorized official must issue an evacuation order or other civil order for the community in which the building is located calling for measures to preserve life and property from the peril of flood. This coverage does not increase the Coverage A or Coverage B limit of liability. b. Property Removed to Safety (1) We will pay up to $1,000 for the reasonable expenses you incur to move insured property to a place other than the described location that contains the property in order to protect it from flood or the imminent danger of flood. Reasonable expenses include the value of work, at the Federal minimum wage, you or a member of your household perform. (2) If you move insured property to a location other than the described location that contains the property in order to protect it from flood or the imminent danger of flood, we will cover such property while at that location for a period of 45 consecutive days from the date you begin to move it there. The personal property that is moved must be placed in a fully enclosed building or otherwise reasonably protected from the elements. (3) Any property removed, including a moveable home described in II.6.b and c, must be placed above ground level or outside of the special flood hazard area. (4) This coverage does not increase the Coverage A or Coverage B limit of liability.

**III.A.6** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> A manufactured home or a travel trailer, as described in the II.C.6. If the manufactured home or travel trailer is in a special flood hazard area, it must be anchored in the following manner at the time of the loss: a. By over-the-top or frame ties to ground anchors; or b. In accordance with the manufacturer’s specifications; or c. In compliance with the community’s floodplain management requirements unless it has been continuously insured by the NFIP at the same described location since September 30, 1982.

## 2. Will it pay my rent while the house is repaired?

**VII.L** · General Conditions · page 167

> Salvage We may permit you to keep damaged property insured under this policy after a loss, and we will reduce the amount of the loss proceeds payable to you under the policy by the value of the salvage.

**VII.R.2** · General Conditions · page 169

> *Loss Settlement*
>
> Replacement Cost Loss Settlement The following loss settlement conditions apply to a single-family dwelling described in R.1.a above: a. We will pay to repair or replace the damaged dwelling after application of the deductible and without deduction for depreciation, but not more than the least of the following amounts: (1) The building limit of liability shown on your Declarations Page; (2) The replacement cost of that part of the dwelling damaged, with materials of like kind and quality and for like use; or (3) The necessary amount actually spent to repair or replace the damaged part of the dwelling for like use. b. If the dwelling is rebuilt at a new location, the cost described above is limited to the cost that would have been incurred if the dwelling had been rebuilt at its former location. c. When the full cost of repair or replacement is more than $1,000, or more than 5 percent of the whole amount of insurance that applies to the dwelling, we will not be liable for any loss under R.2.a above or R.4.a.2 below unless and until actual repair or replacement is completed. d. You may disregard the replacement cost conditions above and make claim under this policy for loss to dwellings on an actual cash value basis. You may then make claim for any additional liability according to R.2.a, b, and c above, provided you notify us of your intent to do so within 180 days after the date of loss. e. If the community in which your dwelling is located has been converted from the Emergency Program to the Regular Program during the current policy term, then we will consider the maximum amount of available NFIP insurance to be the amount that was available at the beginning of the current policy term.

**VII.R.3** · General Conditions · page 169

> *Loss Settlement*
>
> Special Loss Settlement a. The following loss settlement conditions apply to a single-family dwelling that: (1) is a manufactured or mobile home or a travel trailer, as defined in II.C.6.b and c; (2) is at least 16 feet wide when fully assembled and has an area of at least 600 square feet within its perimeter walls when fully assembled; and (3) is your principal residence as specified in R.1.a.1 above. b. If such a dwelling is totally destroyed or damaged to such an extent that, in our judgment, it is not economically feasible to repair, at least to its pre-damage condition, we will, at our discretion pay the least of the following amounts: (1) The lesser of the replacement cost of the dwelling or 1.5 times the actual cash value; or (2) The building limit of liability shown on your Declarations Page. c. If such a dwelling is partially damaged and, in our judgment, it is economically feasible to repair it to its pre-damage condition, we will settle the loss according to the Replacement Cost conditions in R.2 above.

**III.D.4** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> Conditions a. When a building insured under Coverage A—Building Property sustains a loss caused by a flood, our payment for the loss under this Coverage D will be for the increased cost to elevate, floodproof, relocate, or demolish (or any combination of these activities) caused by the enforcement of current State or local floodplain management ordinances or laws. Our payment for eligible demolition activities will be for the cost to demolish and clear the site of the building debris or a portion thereof caused by the enforcement of current State or local floodplain management ordinances or laws. Eligible activities for the cost of clearing the site will include those necessary to discontinue utility service to the site and ensure proper abandonment of on-site utilities. b. When the building is repaired or rebuilt, it must be intended for the same occupancy as the present building unless otherwise required by current floodplain management ordinances or laws.

**VII.N.2** · General Conditions · page 167

> *Mortgage Clause*
>
> Any loss payable under Coverage A— Building Property will be paid to any mortgagee of whom we have actual notice, as well as any other mortgagee or loss payee determined to exist at the time of loss, and you, as interests appear. If more than one mortgagee is named, the order of payment will be the same as the order of precedence of the mortgages.

## 3. Is mold damage covered?

**V.D.4** · Exclusions · page 163

> *We do not insure for direct physical loss caused directly or indirectly by any of the following:*
>
> Water, moisture, mildew, or mold damage that results primarily from any condition: a. Substantially confined to the dwelling; or b. That is within your control, including but not limited to: (1) Design, structural, or mechanical defects; (2) Failure, stoppage, or breakage of water or sewer lines, drains, pumps, fixtures, or equipment; or (3) Failure to inspect and maintain the property after a flood recedes;

**III.D.3** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> Eligibility a. A building insured under Coverage A— Building Property sustaining a loss caused by a flood as defined by this policy must: (1) Be a ‘‘repetitive loss building.’’ A repetitive loss building is one that meets the following conditions: (a) The building is insured by a contract of flood insurance issued under the NFIP. (b) The building has suffered flood damage on two occasions during a 10-year period which ends on the date of the second loss. (c) The cost to repair the flood damage, on average, equaled or exceeded 25 percent of the market value of the building at the time of each flood loss. (d) In addition to the current claim, the NFIP must have paid the previous qualifying claim, and the State or community must have a cumulative, substantial damage provision or repetitive loss provision in its floodplain management law or ordinance being enforced against the building; or (2) Be a building that has had flood damage in which the cost to repair equals or exceeds 50 percent of the market value of the building at the time of the flood. The State or community must have a substantial damage provision in its floodplain management law or ordinance being enforced against the building. b. This Coverage D pays you to comply with State or local floodplain management laws or ordinances that meet the minimum standards of the National Flood Insurance Program found in the Code of Federal Regulations at 44 CFR 60.3. We pay for compliance activities that exceed those standards under these conditions: (1) 3.a.1 above. (2) Elevation or floodproofing in any risk zone to preliminary or advisory base flood elevations provided by FEMA which the State or local government has adopted and is enforcing for flood-damaged buildings in such areas. (This includes compliance activities in B, C, X, or D zones which are being changed to zones with base flood elevations. This also includes compliance activities in zones where base flood elevations are being increased, and a flood-damaged building must comply with the higher advisory base flood elevation.) Increased Cost of Compliance coverage does not apply to situations in B, C, X, or D zones where the community has derived its own elevations and is enforcing elevation or floodproofing requirements for flood-damaged buildings to elevations derived solely by the community. (3) Elevation or floodproofing above the base flood elevation to meet State or local ‘‘free-board’’ requirements, i.e., that a building must be elevated above the base flood elevation. c. Under the minimum NFIP criteria at 44 CFR 60.3(b)(4), States and communities must require the elevation or floodproofing of buildings in unnumbered A zones to the base flood elevation where elevation data is obtained from a Federal, State, or other source. Such compliance activities are eligible for Coverage D. d. Coverage D will pay for the incremental cost, after demolition or relocation, of elevating or floodproofing a building during its rebuilding at the same or another site to meet State or local floodplain management laws or ordinances, subject to Coverage D Exclusion 5.g below. e. Coverage D will pay to bring a flood-damaged building into compliance with State or local floodplain management laws or ordinances even if the building had received a variance before the present loss from the applicable floodplain management requirements.

**VI.A** · Deductibles · page 164

> When a loss is insured under this policy, we will pay only that part of the loss that exceeds your deductible amount, subject to the limit of liability that applies. The deductible amount is shown on the Declarations Page. However, when a building under construction, alteration, or repair does not have at least two rigid exterior walls and a fully secured roof at the time of loss, your deductible amount will be two times the deductible that would otherwise apply to a completed building.

**III.D.1** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> General This policy pays you to comply with a State or local floodplain management law or ordinance affecting repair or reconstruction of a building suffering flood damage. Compliance activities eligible for payment are: elevation, floodproofing, relocation, or demolition (or any combination of these activities) of your building. Eligible floodproofing activities are limited to: a. Non-residential buildings. b. Residential buildings with basements that satisfy FEMA’s standards published in the Code of Federal Regulations [44 CFR 60.6(b) or (c)].

**III.A.5** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> A building under construction, alteration, or repair at the described location. a. If the structure is not yet walled or roofed as described in the definition for building (see II.C.6.a) then coverage applies: (1) Only while such work is in progress; or (2) If such work is halted, only for a period of up to 90 continuous days thereafter. b. However, coverage does not apply until the building is walled and roofed if the lowest floor, including the basement floor, of a non-elevated building or the lowest elevated floor of an elevated building is: (1) Below the base flood elevation in Zones AH, AE, A1–A30, AR, AR/AE, AR/AH, AR/A1– A30, AR/A, AR/AO; or (2) Below the base flood elevation adjusted to include the effect of wave action in Zones VE or V1–V30. The lowest floor level is based on the bottom of the lowest horizontal structural member of the floor in Zones VE or V1–V30 or the top of the floor in Zones AH, AE, A1– A30, AR, AR/AE, AR/AH, AR/A1–A30, AR/A, and AR/AO.

## 4. Is damage from a sewer backup covered?

**V.D.5** · Exclusions · page 163

> *We do not insure for direct physical loss caused directly or indirectly by any of the following:*
>
> Water or water-borne material that: a. Backs up through sewers or drains; b. Discharges or overflows from a sump, sump pump, or related equipment; or c. Seeps or leaks on or through the insured property; unless there is a flood in the area and the flood is the proximate cause of the sewer or drain backup, sump pump discharge or overflow, or the seepage of water;

**V.D.4** · Exclusions · page 163

> *We do not insure for direct physical loss caused directly or indirectly by any of the following:*
>
> Water, moisture, mildew, or mold damage that results primarily from any condition: a. Substantially confined to the dwelling; or b. That is within your control, including but not limited to: (1) Design, structural, or mechanical defects; (2) Failure, stoppage, or breakage of water or sewer lines, drains, pumps, fixtures, or equipment; or (3) Failure to inspect and maintain the property after a flood recedes;

**III.D.1** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> General This policy pays you to comply with a State or local floodplain management law or ordinance affecting repair or reconstruction of a building suffering flood damage. Compliance activities eligible for payment are: elevation, floodproofing, relocation, or demolition (or any combination of these activities) of your building. Eligible floodproofing activities are limited to: a. Non-residential buildings. b. Residential buildings with basements that satisfy FEMA’s standards published in the Code of Federal Regulations [44 CFR 60.6(b) or (c)].

**III.D.4** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> Conditions a. When a building insured under Coverage A—Building Property sustains a loss caused by a flood, our payment for the loss under this Coverage D will be for the increased cost to elevate, floodproof, relocate, or demolish (or any combination of these activities) caused by the enforcement of current State or local floodplain management ordinances or laws. Our payment for eligible demolition activities will be for the cost to demolish and clear the site of the building debris or a portion thereof caused by the enforcement of current State or local floodplain management ordinances or laws. Eligible activities for the cost of clearing the site will include those necessary to discontinue utility service to the site and ensure proper abandonment of on-site utilities. b. When the building is repaired or rebuilt, it must be intended for the same occupancy as the present building unless otherwise required by current floodplain management ordinances or laws.

**IV.8** · Property Not Insured · page 162

> *We do not insure any of the following:*
>
> Underground structures and equipment, including wells, septic tanks, and septic systems.

## 5. Will it pay for damage from an earthquake?

**III.C.2** · Property Insured · page 160

> *Coverage C—Other Coverages*
>
> Loss Avoidance Measures a. Sandbags, Supplies, and Labor (1) We will pay up to $1,000 for costs you incur to protect the insured building from a flood or imminent danger of flood, for the following: (a) Your reasonable expenses to buy: (i) Sandbags, including sand to fill them; (ii) Fill for temporary levees; (iii) Pumps; and (iv) Plastic sheeting and lumber used in connection with these items. (b) The value of work, at the Federal minimum wage, that you or a member of your household perform. (2) This coverage for Sandbags, Supplies, and Labor only applies if damage to insured property by or from flood is imminent and the threat of flood damage is apparent enough to lead a person of common prudence to anticipate flood damage. One of the following must also occur: (a) A general and temporary condition of flooding in the area near the described location must occur, even if the flood does not reach the building; or (b) A legally authorized official must issue an evacuation order or other civil order for the community in which the building is located calling for measures to preserve life and property from the peril of flood. This coverage does not increase the Coverage A or Coverage B limit of liability. b. Property Removed to Safety (1) We will pay up to $1,000 for the reasonable expenses you incur to move insured property to a place other than the described location that contains the property in order to protect it from flood or the imminent danger of flood. Reasonable expenses include the value of work, at the Federal minimum wage, you or a member of your household perform. (2) If you move insured property to a location other than the described location that contains the property in order to protect it from flood or the imminent danger of flood, we will cover such property while at that location for a period of 45 consecutive days from the date you begin to move it there. The personal property that is moved must be placed in a fully enclosed building or otherwise reasonably protected from the elements. (3) Any property removed, including a moveable home described in II.6.b and c, must be placed above ground level or outside of the special flood hazard area. (4) This coverage does not increase the Coverage A or Coverage B limit of liability.

**IV.11** · Property Not Insured · page 163

> *We do not insure any of the following:*
>
> Buildings or units and all their contents if more than 49 percent of the actual cash value of the building is below ground, unless the lowest level is at or above the base flood elevation and is below ground by reason of earth having been used as insulation material in conjunction with energy efficient building techniques.

**VII.R.2** · General Conditions · page 169

> *Loss Settlement*
>
> Replacement Cost Loss Settlement The following loss settlement conditions apply to a single-family dwelling described in R.1.a above: a. We will pay to repair or replace the damaged dwelling after application of the deductible and without deduction for depreciation, but not more than the least of the following amounts: (1) The building limit of liability shown on your Declarations Page; (2) The replacement cost of that part of the dwelling damaged, with materials of like kind and quality and for like use; or (3) The necessary amount actually spent to repair or replace the damaged part of the dwelling for like use. b. If the dwelling is rebuilt at a new location, the cost described above is limited to the cost that would have been incurred if the dwelling had been rebuilt at its former location. c. When the full cost of repair or replacement is more than $1,000, or more than 5 percent of the whole amount of insurance that applies to the dwelling, we will not be liable for any loss under R.2.a above or R.4.a.2 below unless and until actual repair or replacement is completed. d. You may disregard the replacement cost conditions above and make claim under this policy for loss to dwellings on an actual cash value basis. You may then make claim for any additional liability according to R.2.a, b, and c above, provided you notify us of your intent to do so within 180 days after the date of loss. e. If the community in which your dwelling is located has been converted from the Emergency Program to the Regular Program during the current policy term, then we will consider the maximum amount of available NFIP insurance to be the amount that was available at the beginning of the current policy term.

**III.D.4** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> Conditions a. When a building insured under Coverage A—Building Property sustains a loss caused by a flood, our payment for the loss under this Coverage D will be for the increased cost to elevate, floodproof, relocate, or demolish (or any combination of these activities) caused by the enforcement of current State or local floodplain management ordinances or laws. Our payment for eligible demolition activities will be for the cost to demolish and clear the site of the building debris or a portion thereof caused by the enforcement of current State or local floodplain management ordinances or laws. Eligible activities for the cost of clearing the site will include those necessary to discontinue utility service to the site and ensure proper abandonment of on-site utilities. b. When the building is repaired or rebuilt, it must be intended for the same occupancy as the present building unless otherwise required by current floodplain management ordinances or laws.

**III.D.1** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> General This policy pays you to comply with a State or local floodplain management law or ordinance affecting repair or reconstruction of a building suffering flood damage. Compliance activities eligible for payment are: elevation, floodproofing, relocation, or demolition (or any combination of these activities) of your building. Eligible floodproofing activities are limited to: a. Non-residential buildings. b. Residential buildings with basements that satisfy FEMA’s standards published in the Code of Federal Regulations [44 CFR 60.6(b) or (c)].

## 6. My walls went mouldy because I did not dry them out. Is that covered?

**V.D.4** · Exclusions · page 163

> *We do not insure for direct physical loss caused directly or indirectly by any of the following:*
>
> Water, moisture, mildew, or mold damage that results primarily from any condition: a. Substantially confined to the dwelling; or b. That is within your control, including but not limited to: (1) Design, structural, or mechanical defects; (2) Failure, stoppage, or breakage of water or sewer lines, drains, pumps, fixtures, or equipment; or (3) Failure to inspect and maintain the property after a flood recedes;

**III.A.2** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> Additions and extensions attached to and in contact with the dwelling by means of a rigid exterior wall, a solid load-bearing interior wall, a stairway, an elevated walkway, or a roof. At your option, additions and extensions connected by any of these methods may be separately insured. Additions and extensions attached to and in contact with the building by means of a common interior wall that is not a solid load-bearing wall are always considered part of the dwelling and cannot be separately insured.

**VI.A** · Deductibles · page 164

> When a loss is insured under this policy, we will pay only that part of the loss that exceeds your deductible amount, subject to the limit of liability that applies. The deductible amount is shown on the Declarations Page. However, when a building under construction, alteration, or repair does not have at least two rigid exterior walls and a fully secured roof at the time of loss, your deductible amount will be two times the deductible that would otherwise apply to a completed building.

**III.B.7** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> If you are the owner of a unit and have insured personal property under Coverage B in this policy, we will also cover your interior walls, floor, and ceiling (not otherwise insured under a flood insurance policy purchased by your condominium association) for not more than 10 percent of the limit of liability shown for personal property on the Declarations Page. Use of this insurance is at your option but reduces the personal property limit of liability.

**IV.12** · Property Not Insured · page 163

> *We do not insure any of the following:*
>
> Fences, retaining walls, seawalls, bulkheads, wharves, piers, bridges, and docks.

## 7. Is wind damage from a storm covered?

**V.D.3** · Exclusions · page 163

> *We do not insure for direct physical loss caused directly or indirectly by any of the following:*
>
> Rain, snow, sleet, hail, or water spray;

**III.A.5** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> A building under construction, alteration, or repair at the described location. a. If the structure is not yet walled or roofed as described in the definition for building (see II.C.6.a) then coverage applies: (1) Only while such work is in progress; or (2) If such work is halted, only for a period of up to 90 continuous days thereafter. b. However, coverage does not apply until the building is walled and roofed if the lowest floor, including the basement floor, of a non-elevated building or the lowest elevated floor of an elevated building is: (1) Below the base flood elevation in Zones AH, AE, A1–A30, AR, AR/AE, AR/AH, AR/A1– A30, AR/A, AR/AO; or (2) Below the base flood elevation adjusted to include the effect of wave action in Zones VE or V1–V30. The lowest floor level is based on the bottom of the lowest horizontal structural member of the floor in Zones VE or V1–V30 or the top of the floor in Zones AH, AE, A1– A30, AR, AR/AE, AR/AH, AR/A1–A30, AR/A, and AR/AO.

**III.A.6** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> A manufactured home or a travel trailer, as described in the II.C.6. If the manufactured home or travel trailer is in a special flood hazard area, it must be anchored in the following manner at the time of the loss: a. By over-the-top or frame ties to ground anchors; or b. In accordance with the manufacturer’s specifications; or c. In compliance with the community’s floodplain management requirements unless it has been continuously insured by the NFIP at the same described location since September 30, 1982.

**V.D.8** · Exclusions · page 163

> *We do not insure for direct physical loss caused directly or indirectly by any of the following:*
>
> Theft, fire, explosion, wind, or windstorm;

**III.D.3** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> Eligibility a. A building insured under Coverage A— Building Property sustaining a loss caused by a flood as defined by this policy must: (1) Be a ‘‘repetitive loss building.’’ A repetitive loss building is one that meets the following conditions: (a) The building is insured by a contract of flood insurance issued under the NFIP. (b) The building has suffered flood damage on two occasions during a 10-year period which ends on the date of the second loss. (c) The cost to repair the flood damage, on average, equaled or exceeded 25 percent of the market value of the building at the time of each flood loss. (d) In addition to the current claim, the NFIP must have paid the previous qualifying claim, and the State or community must have a cumulative, substantial damage provision or repetitive loss provision in its floodplain management law or ordinance being enforced against the building; or (2) Be a building that has had flood damage in which the cost to repair equals or exceeds 50 percent of the market value of the building at the time of the flood. The State or community must have a substantial damage provision in its floodplain management law or ordinance being enforced against the building. b. This Coverage D pays you to comply with State or local floodplain management laws or ordinances that meet the minimum standards of the National Flood Insurance Program found in the Code of Federal Regulations at 44 CFR 60.3. We pay for compliance activities that exceed those standards under these conditions: (1) 3.a.1 above. (2) Elevation or floodproofing in any risk zone to preliminary or advisory base flood elevations provided by FEMA which the State or local government has adopted and is enforcing for flood-damaged buildings in such areas. (This includes compliance activities in B, C, X, or D zones which are being changed to zones with base flood elevations. This also includes compliance activities in zones where base flood elevations are being increased, and a flood-damaged building must comply with the higher advisory base flood elevation.) Increased Cost of Compliance coverage does not apply to situations in B, C, X, or D zones where the community has derived its own elevations and is enforcing elevation or floodproofing requirements for flood-damaged buildings to elevations derived solely by the community. (3) Elevation or floodproofing above the base flood elevation to meet State or local ‘‘free-board’’ requirements, i.e., that a building must be elevated above the base flood elevation. c. Under the minimum NFIP criteria at 44 CFR 60.3(b)(4), States and communities must require the elevation or floodproofing of buildings in unnumbered A zones to the base flood elevation where elevation data is obtained from a Federal, State, or other source. Such compliance activities are eligible for Coverage D. d. Coverage D will pay for the incremental cost, after demolition or relocation, of elevating or floodproofing a building during its rebuilding at the same or another site to meet State or local floodplain management laws or ordinances, subject to Coverage D Exclusion 5.g below. e. Coverage D will pay to bring a flood-damaged building into compliance with State or local floodplain management laws or ordinances even if the building had received a variance before the present loss from the applicable floodplain management requirements.

## 8. The power went out and the food in my freezer spoiled. Is that covered?

**V.D.2** · Exclusions · page 163

> *We do not insure for direct physical loss caused directly or indirectly by any of the following:*
>
> Freezing or thawing;

**V.D.7** · Exclusions · page 163

> *We do not insure for direct physical loss caused directly or indirectly by any of the following:*
>
> Power, heating, or cooling failure unless the failure results from direct physical loss by or from flood to power, heating, or cooling equipment on the described location;

**V.D.4** · Exclusions · page 163

> *We do not insure for direct physical loss caused directly or indirectly by any of the following:*
>
> Water, moisture, mildew, or mold damage that results primarily from any condition: a. Substantially confined to the dwelling; or b. That is within your control, including but not limited to: (1) Design, structural, or mechanical defects; (2) Failure, stoppage, or breakage of water or sewer lines, drains, pumps, fixtures, or equipment; or (3) Failure to inspect and maintain the property after a flood recedes;

**III.A.7** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> The following items of property which are insured under Coverage A only: a. Awnings and canopies; b. Blinds; c. Built-in dishwashers; d. Built-in microwave ovens; e. Carpet permanently installed over unfinished flooring; f. Central air conditioners; g. Elevator equipment; h. Fire sprinkler systems; i. Walk-in freezers; j. Furnaces and radiators; k. Garbage disposal units; l. Hot water heaters, including solar water heaters; m. Light fixtures; n. Outdoor antennas and aerials fastened to buildings; o. Permanently installed cupboards, bookcases, cabinets, paneling, and wallpaper; p. Plumbing fixtures; q. Pumps and machinery for operating pumps; r. Ranges, cooking stoves, and ovens; s. Refrigerators; and t. Wall mirrors, permanently installed.

**III.B.5** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> Coverage for items of property below the lowest elevated floor of an elevated post-FIRM building located in Zones A1–A30, AE, AH, AR, AR/A, AR/AE, AR/AH, AR/A1–A30, V1–V30, or VE, or in a basement regardless of the zone, is limited to the following items, if installed in their functioning locations and, if necessary for operation, connected to a power source: a. Air conditioning units, portable or window type; b. Clothes washers and dryers; and c. Food freezers, other than walk-in, and food in any freezer.

## 9. Is my car covered if the garage floods?

**III.A.3** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> A detached garage at the described location. Coverage is limited to no more than 10 percent of the limit of liability on the dwelling. Use of this insurance is at your option but reduces the building limit of liability. We do not cover any detached garage used or held for use for residential ( i.e., dwelling), business, or farming purposes.

**VII.Q.1** · General Conditions · page 167

> *Continuous Lake Flooding*
>
> If an insured building has been flooded by rising lake waters continuously for 90 days or more and it appears reasonably certain that a continuation of this flooding will result in an insured loss to the insured building equal to or greater than the building policy limits plus the deductible or the maximum payable under the policy for any one building loss, we will pay you the lesser of these two amounts without waiting for the further damage to occur if you sign a release agreeing: a. To make no further claim under this policy; b. Not to seek renewal of this policy; c. Not to apply for any flood insurance under the Act for property at the described location; d. Not to seek a premium refund for current or prior terms. If the policy term ends before the insured building has been flooded continuously for 90 days, the provisions of this paragraph Q.1 will apply when the insured building suffers a covered loss before the policy term ends.

**II.B** · Definitions · page 156

> Flood, as used in this flood insurance policy, means: A general and temporary condition of partial or complete inundation of two or more acres of normally dry land area or of two or more properties (one of which is your property) from: a. Overflow of inland or tidal waters; b. Unusual and rapid accumulation or runoff of surface waters from any source; c. Mudflow. Collapse or subsidence of land along the shore of a lake or similar body of water as a result of erosion or undermining caused by waves or currents of water exceeding anticipated cyclical levels that result in a flood as defined in B.1.a above.

**III.A.6** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> A manufactured home or a travel trailer, as described in the II.C.6. If the manufactured home or travel trailer is in a special flood hazard area, it must be anchored in the following manner at the time of the loss: a. By over-the-top or frame ties to ground anchors; or b. In accordance with the manufacturer’s specifications; or c. In compliance with the community’s floodplain management requirements unless it has been continuously insured by the NFIP at the same described location since September 30, 1982.

**III.C.2** · Property Insured · page 160

> *Coverage C—Other Coverages*
>
> Loss Avoidance Measures a. Sandbags, Supplies, and Labor (1) We will pay up to $1,000 for costs you incur to protect the insured building from a flood or imminent danger of flood, for the following: (a) Your reasonable expenses to buy: (i) Sandbags, including sand to fill them; (ii) Fill for temporary levees; (iii) Pumps; and (iv) Plastic sheeting and lumber used in connection with these items. (b) The value of work, at the Federal minimum wage, that you or a member of your household perform. (2) This coverage for Sandbags, Supplies, and Labor only applies if damage to insured property by or from flood is imminent and the threat of flood damage is apparent enough to lead a person of common prudence to anticipate flood damage. One of the following must also occur: (a) A general and temporary condition of flooding in the area near the described location must occur, even if the flood does not reach the building; or (b) A legally authorized official must issue an evacuation order or other civil order for the community in which the building is located calling for measures to preserve life and property from the peril of flood. This coverage does not increase the Coverage A or Coverage B limit of liability. b. Property Removed to Safety (1) We will pay up to $1,000 for the reasonable expenses you incur to move insured property to a place other than the described location that contains the property in order to protect it from flood or the imminent danger of flood. Reasonable expenses include the value of work, at the Federal minimum wage, you or a member of your household perform. (2) If you move insured property to a location other than the described location that contains the property in order to protect it from flood or the imminent danger of flood, we will cover such property while at that location for a period of 45 consecutive days from the date you begin to move it there. The personal property that is moved must be placed in a fully enclosed building or otherwise reasonably protected from the elements. (3) Any property removed, including a moveable home described in II.6.b and c, must be placed above ground level or outside of the special flood hazard area. (4) This coverage does not increase the Coverage A or Coverage B limit of liability.

## 10. Is cash I keep at home covered?

**III.B.8** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> Special Limits. We will pay no more than $2,500 for any one loss to one or more of the following kinds of personal property: a. Artwork, photographs, collectibles, or memorabilia, including but not limited to, porcelain or other figures, and sports cards; b. Rare books or autographed items; c. Jewelry, watches, precious and semi-precious stones, or articles of gold, silver, or platinum; d. Furs or any article containing fur that represents its principal value; or e. Personal property used in any business.

**VII.R.1** · General Conditions · page 169

> *Loss Settlement*
>
> Introduction This policy provides three methods of settling losses: Replacement Cost, Special Loss Settlement, and Actual Cash Value. Each method is used for a different type of property, as explained in paragraphs a–c below. a. Replacement Cost Loss Settlement, described in R.2 below, applies to a single-family dwelling provided: (1) It is your principal residence; and (2) At the time of loss, the amount of insurance in this policy that applies to the dwelling is 80 percent or more of its full replacement cost immediately before the loss, or is the maximum amount of insurance available under the NFIP. b. Special Loss Settlement, described in R.3 below, applies to a single-family dwelling that is a manufactured or mobile home or a travel trailer. c. Actual Cash Value Loss Settlement applies to a single-family dwelling not subject to replacement cost or special loss settlement, and to the property listed in R.4 below.

**III.B.9** · Property Insured · page 160

> *Coverage B—Personal Property*
>
> We will pay only for the functional value of antiques.

**VII.R.4** · General Conditions · page 169

> *Loss Settlement*
>
> Actual Cash Value Loss Settlement The types of property noted below are subject to actual cash value (or in the case of R.4.a.2., below, proportional) loss settlement. a. A dwelling, at the time of loss, when the amount of insurance on the dwelling is both less than 80 percent of its full replacement cost immediately before the loss and less than the maximum amount of insurance available under the NFIP. In that case, we will pay the greater of the following amounts, but not more than the amount of insurance that applies to that dwelling: (1) The actual cash value, as defined in II.C.2, of the damaged part of the dwelling; or (2) A proportion of the cost to repair or replace the damaged part of the dwelling, without deduction for physical depreciation and after application of the deductible. This proportion is determined as follows: If 80 percent of the full replacement cost of the dwelling is less than the maximum amount of insurance available under the NFIP, then the proportion is determined by dividing the actual amount of insurance on the dwelling by the amount of insurance that represents 80 percent of its full replacement cost. But if 80 percent of the full replacement cost of the dwelling is greater than the maximum amount of insurance available under the NFIP, then the proportion is determined by dividing the actual amount of insurance on the dwelling by the maximum amount of insurance available under the NFIP. b. A two-, three-, or four-family dwelling. c. A unit that is not used exclusively for single-family dwelling purposes. d. Detached garages. e. Personal property. f. Appliances, carpets, and carpet pads. g. Outdoor awnings, outdoor antennas or aerials of any type, and other outdoor equipment. h. Any property insured under this policy that is abandoned after a loss and remains as debris anywhere on the described location. i. A dwelling that is not your principal residence.

**III.B.4** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> Coverage for personal property includes the following property, subject to B.1 above, which is insured under Coverage B only: a. Air conditioning units, portable or window type; b. Carpets, not permanently installed, over unfinished flooring; c. Carpets over finished flooring; d. Clothes washers and dryers; e. ‘‘Cook-out’’ grills; f. Food freezers, other than walk-in, and food in any freezer; and g. Portable microwave ovens and portable dishwashers.

## 11. Is my swimming pool covered?

**IV.14** · Property Not Insured · page 163

> *We do not insure any of the following:*
>
> Hot tubs and spas that are not bathroom fixtures, and swimming pools, and their equipment, such as, but not limited to, heaters, filters, pumps, and pipes, wherever located.

**III.B.3** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> Personal property in a building that is not fully enclosed must be secured to prevent flotation out of the building. If the personal property does float out during a flood, it will be conclusively presumed that it was not reasonably secured. In that case, there is no coverage for such property.

**VII.Q.1** · General Conditions · page 167

> *Continuous Lake Flooding*
>
> If an insured building has been flooded by rising lake waters continuously for 90 days or more and it appears reasonably certain that a continuation of this flooding will result in an insured loss to the insured building equal to or greater than the building policy limits plus the deductible or the maximum payable under the policy for any one building loss, we will pay you the lesser of these two amounts without waiting for the further damage to occur if you sign a release agreeing: a. To make no further claim under this policy; b. Not to seek renewal of this policy; c. Not to apply for any flood insurance under the Act for property at the described location; d. Not to seek a premium refund for current or prior terms. If the policy term ends before the insured building has been flooded continuously for 90 days, the provisions of this paragraph Q.1 will apply when the insured building suffers a covered loss before the policy term ends.

**VII.Q.2** · General Conditions · page 168

> *Continuous Lake Flooding*
>
> If your insured building is subject to continuous lake flooding from a closed basin lake, you may elect to file a claim under either paragraph Q.1 above or Q.2 (A ‘‘closed basin lake’’ is a natural lake from which water leaves primarily through evaporation and whose surface area now exceeds or has exceeded one square mile at any time in the recorded past. Most of the nation’s closed basin lakes are in the western half of the United States where annual evaporation exceeds annual precipitation and where lake levels and surface areas are subject to considerable fluctuation due to wide variations in the climate. These lakes may overtop their basins on rare occasions.) Under this paragraph Q.2, we will pay your claim as if the building is a total loss even though it has not been continuously inundated for 90 days, subject to the following conditions: a. Lake floodwaters must damage or imminently threaten to damage your building. b. Before approval of your claim, you must: (1) Agree to a claim payment that reflects your buying back the salvage on a negotiated basis; and (2) Grant the conservation easement described in FEMA’s ‘‘Policy Guidance for Closed Basin Lakes’’ to be recorded in the office of the local recorder of deeds. FEMA, in consultation with the community in which the property is located, will identify on a map an area or areas of special consideration (ASC) in which there is a potential for flood damage from continuous lake flooding. FEMA will give the community the agreed-upon map showing the ASC. This easement will only apply to that portion of the property in the ASC. It will allow certain agricultural and recreational uses of the land. The only structures it will allow on any portion of the property within the ASC are certain simple agricultural and recreational structures. If any of these allowable structures are insurable buildings under the NFIP and are insured under the NFIP, they will not be eligible for the benefits of this paragraph Q.2. If a U.S. Army Corps of Engineers certified flood control project or otherwise certified flood control project later protects the property, FEMA will, upon request, amend the ASC to remove areas protected by those projects. The restrictions of the easement will then no longer apply to any portion of the property removed from the ASC; and (3) Comply with paragraphs Q.1.a through Q.1.d above. c. Within 90 days of approval of your claim, you must move your building to a new location outside the ASC. FEMA will give you an additional 30 days to move if you show there is sufficient reason to extend the time. d. Before the final payment of your claim, you must acquire an elevation certificate and a floodplain development permit from the local floodplain administrator for the new location of your building. e. Before the approval of your claim, the community having jurisdiction over your building must: (1) Adopt a permanent land use ordinance, or a temporary moratorium for a period not to exceed 6 months to be followed immediately by a permanent land use ordinance that is consistent with the provisions specified in the easement required in paragraph Q.2.b above; (2) Agree to declare and report any violations of this ordinance to FEMA so that under Section 1316 of the National Flood Insurance Act of 1968, as amended, flood insurance to the building can be denied; and (3) Agree to maintain as deed-restricted, for purposes compatible with open space or agricultural or recreational use only, any affected property the community acquires an interest in. These deed restrictions must be consistent with the provisions of paragraph Q.2.b above, except that, even if a certified project protects the property, the land use restrictions continue to apply if the property was acquired under the Hazard Mitigation Grant Program or the Flood Mitigation Assistance Program. If a non-profit land trust organization receives the property as a donation, that organization must maintain the property as deed-restricted, consistent with the provisions of paragraph Q2.b above. f. Before the approval of your claim, the affected State must take all action set forth in FEMA’s ‘‘Policy Guidance for Closed Basin Lakes.’’ g. You must have NFIP flood insurance coverage continuously in effect from a date established by FEMA until you file a claim under paragraph Q.2. If a subsequent owner buys NFIP insurance that goes into effect within 60 days of the date of transfer of title, any gap in coverage during that 60-day period will not be a violation of this continuous coverage requirement. For the purpose of honoring a claim under this paragraph Q.2, we will not consider to be in effect any increased coverage that became effective after the date established by FEMA. The exception to this is any in-creased coverage in the amount suggested by your insurer as an inflation adjustment. h. This paragraph Q.2 will be in effect for a community when the FEMA Regional Administrator for the affected region provides to the community, in writing, the following: (1) Confirmation that the community and the State are in compliance with the conditions in paragraphs Q.2.e and Q.2.f above; and (2) The date by which you must have flood insurance in effect.

**III.B.7** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> If you are the owner of a unit and have insured personal property under Coverage B in this policy, we will also cover your interior walls, floor, and ceiling (not otherwise insured under a flood insurance policy purchased by your condominium association) for not more than 10 percent of the limit of liability shown for personal property on the Declarations Page. Use of this insurance is at your option but reduces the personal property limit of liability.

## 12. Are the trees and plants in my yard covered?

**V.E** · Exclusions · page 163

> We do not insure for loss to any building or personal property located on land leased from the Federal Government, arising from or incident to the flooding of the land by the Federal Government, where the lease expressly holds the Federal Government harmless under flood insurance issued under any Federal Government program.

**IV.6** · Property Not Insured · page 162

> *We do not insure any of the following:*
>
> Land, land values, lawns, trees, shrubs, plants, growing crops, or animals.

**V.F** · Exclusions · page 164

> We do not pay for the testing for or monitoring of pollutants unless required by law or ordinance.

**IV.9** · Property Not Insured · page 162

> *We do not insure any of the following:*
>
> Those portions of walks, walkways, decks, driveways, patios and other surfaces, all whether protected by a roof or not, located outside the perimeter, exterior walls of the insured building or the building in which the insured unit is located.

**V.D.3** · Exclusions · page 163

> *We do not insure for direct physical loss caused directly or indirectly by any of the following:*
>
> Rain, snow, sleet, hail, or water spray;

## 13. What is the most it pays for artwork?

**III.B.8** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> Special Limits. We will pay no more than $2,500 for any one loss to one or more of the following kinds of personal property: a. Artwork, photographs, collectibles, or memorabilia, including but not limited to, porcelain or other figures, and sports cards; b. Rare books or autographed items; c. Jewelry, watches, precious and semi-precious stones, or articles of gold, silver, or platinum; d. Furs or any article containing fur that represents its principal value; or e. Personal property used in any business.

**VII.M.1** · General Conditions · page 167

> *Each party will:*
>
> Pay its own appraiser; and

**III.B.9** · Property Insured · page 160

> *Coverage B—Personal Property*
>
> We will pay only for the functional value of antiques.

**III.C.2** · Property Insured · page 160

> *Coverage C—Other Coverages*
>
> Loss Avoidance Measures a. Sandbags, Supplies, and Labor (1) We will pay up to $1,000 for costs you incur to protect the insured building from a flood or imminent danger of flood, for the following: (a) Your reasonable expenses to buy: (i) Sandbags, including sand to fill them; (ii) Fill for temporary levees; (iii) Pumps; and (iv) Plastic sheeting and lumber used in connection with these items. (b) The value of work, at the Federal minimum wage, that you or a member of your household perform. (2) This coverage for Sandbags, Supplies, and Labor only applies if damage to insured property by or from flood is imminent and the threat of flood damage is apparent enough to lead a person of common prudence to anticipate flood damage. One of the following must also occur: (a) A general and temporary condition of flooding in the area near the described location must occur, even if the flood does not reach the building; or (b) A legally authorized official must issue an evacuation order or other civil order for the community in which the building is located calling for measures to preserve life and property from the peril of flood. This coverage does not increase the Coverage A or Coverage B limit of liability. b. Property Removed to Safety (1) We will pay up to $1,000 for the reasonable expenses you incur to move insured property to a place other than the described location that contains the property in order to protect it from flood or the imminent danger of flood. Reasonable expenses include the value of work, at the Federal minimum wage, you or a member of your household perform. (2) If you move insured property to a location other than the described location that contains the property in order to protect it from flood or the imminent danger of flood, we will cover such property while at that location for a period of 45 consecutive days from the date you begin to move it there. The personal property that is moved must be placed in a fully enclosed building or otherwise reasonably protected from the elements. (3) Any property removed, including a moveable home described in II.6.b and c, must be placed above ground level or outside of the special flood hazard area. (4) This coverage does not increase the Coverage A or Coverage B limit of liability.

**VII.M** · General Conditions · page 167

> Appraisal If you and we fail to agree on the actual cash value or, if applicable, replacement cost of your damaged property to settle upon the amount of loss, then either may demand an appraisal of the loss. In this event, you and we will each choose a competent and impartial appraiser within 20 days after receiving a written request from the other. The two appraisers will choose an umpire. If they cannot agree upon an umpire within 15 days, you or we may request that the choice be made by a judge of a court of record in the state where the insured property is located. The appraisers will separately state the actual cash value, the replacement cost, and the amount of loss to each item. If the appraisers submit a written report of an agreement to us, the amount agreed upon will be the amount of loss. If they fail to agree, they will submit their differences to the umpire. A decision agreed to by any two will set the amount of actual cash value and loss, or if it applies, the replacement cost and loss. Each party will:

## 14. Is there a limit on what it pays for my jewellery?

**III.B.8** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> Special Limits. We will pay no more than $2,500 for any one loss to one or more of the following kinds of personal property: a. Artwork, photographs, collectibles, or memorabilia, including but not limited to, porcelain or other figures, and sports cards; b. Rare books or autographed items; c. Jewelry, watches, precious and semi-precious stones, or articles of gold, silver, or platinum; d. Furs or any article containing fur that represents its principal value; or e. Personal property used in any business.

**III.B.9** · Property Insured · page 160

> *Coverage B—Personal Property*
>
> We will pay only for the functional value of antiques.

**III.D.2** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> Limit of Liability We will pay you up to $30,000 under this Coverage D—Increased Cost of Compliance, which only applies to policies with building coverage (Coverage A). Our payment of claims under Coverage D is in addition to the amount of coverage which you selected on the application and which appears on the Declarations Page. But the maximum you can collect under this policy for both Coverage A—Building Property and Coverage D—Increased Cost of Compliance cannot exceed the maximum permitted under the Act. We do not charge a separate deductible for a claim under Coverage D.

**VII.D.2** · General Conditions · page 164

> *Insufficient Premium or Rating Information*
>
> Reforming the Policy with Reduced Coverage. Except as otherwise provided in VII.D.1, if the premium we received from you was not sufficient to buy the kinds and amounts of coverage you requested, we will provide only the kinds and amounts of coverage that can be purchased for the premium payment we received. a. For the purpose of determining whether your premium payment is sufficient to buy the kinds and amounts of coverage you requested, we will first deduct the costs of all applicable fees and surcharges. b. If the amount paid, after deducting the costs of all applicable fees and surcharges, is not sufficient to buy any amount of coverage, your payment will be refunded. Unless the policy is reformed to increase the coverage amount to the amount originally requested pursuant to VII.D.3, this policy will be cancelled, and no claims will be paid under this policy. c. Coverage limits on the reformed policy will be based upon the amount of premium submitted per type of coverage, but will not exceed the amount originally requested.

**VII.M.1** · General Conditions · page 167

> *Each party will:*
>
> Pay its own appraiser; and

## 15. How much of my detached garage is covered?

**III.A.3** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> A detached garage at the described location. Coverage is limited to no more than 10 percent of the limit of liability on the dwelling. Use of this insurance is at your option but reduces the building limit of liability. We do not cover any detached garage used or held for use for residential ( i.e., dwelling), business, or farming purposes.

**III.C.2** · Property Insured · page 160

> *Coverage C—Other Coverages*
>
> Loss Avoidance Measures a. Sandbags, Supplies, and Labor (1) We will pay up to $1,000 for costs you incur to protect the insured building from a flood or imminent danger of flood, for the following: (a) Your reasonable expenses to buy: (i) Sandbags, including sand to fill them; (ii) Fill for temporary levees; (iii) Pumps; and (iv) Plastic sheeting and lumber used in connection with these items. (b) The value of work, at the Federal minimum wage, that you or a member of your household perform. (2) This coverage for Sandbags, Supplies, and Labor only applies if damage to insured property by or from flood is imminent and the threat of flood damage is apparent enough to lead a person of common prudence to anticipate flood damage. One of the following must also occur: (a) A general and temporary condition of flooding in the area near the described location must occur, even if the flood does not reach the building; or (b) A legally authorized official must issue an evacuation order or other civil order for the community in which the building is located calling for measures to preserve life and property from the peril of flood. This coverage does not increase the Coverage A or Coverage B limit of liability. b. Property Removed to Safety (1) We will pay up to $1,000 for the reasonable expenses you incur to move insured property to a place other than the described location that contains the property in order to protect it from flood or the imminent danger of flood. Reasonable expenses include the value of work, at the Federal minimum wage, you or a member of your household perform. (2) If you move insured property to a location other than the described location that contains the property in order to protect it from flood or the imminent danger of flood, we will cover such property while at that location for a period of 45 consecutive days from the date you begin to move it there. The personal property that is moved must be placed in a fully enclosed building or otherwise reasonably protected from the elements. (3) Any property removed, including a moveable home described in II.6.b and c, must be placed above ground level or outside of the special flood hazard area. (4) This coverage does not increase the Coverage A or Coverage B limit of liability.

**III.A.7** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> The following items of property which are insured under Coverage A only: a. Awnings and canopies; b. Blinds; c. Built-in dishwashers; d. Built-in microwave ovens; e. Carpet permanently installed over unfinished flooring; f. Central air conditioners; g. Elevator equipment; h. Fire sprinkler systems; i. Walk-in freezers; j. Furnaces and radiators; k. Garbage disposal units; l. Hot water heaters, including solar water heaters; m. Light fixtures; n. Outdoor antennas and aerials fastened to buildings; o. Permanently installed cupboards, bookcases, cabinets, paneling, and wallpaper; p. Plumbing fixtures; q. Pumps and machinery for operating pumps; r. Ranges, cooking stoves, and ovens; s. Refrigerators; and t. Wall mirrors, permanently installed.

**III.A.8** · Property Insured · page 159

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> Items of property below the lowest elevated floor of an elevated post-FIRM building located in Zones A1–A30, AE, AH, AR, AR/A, AR/AE, AR/AH, AR/A1–A30, V1–V30, or VE, or in a basement regardless of the zone. Coverage is limited to the following: a. Any of the following items, if installed in their functioning locations and, if necessary for operation, connected to a power source: (1) Central air conditioners; (2) Cisterns and the water in them; (3) Drywall for walls and ceilings in a basement and the cost of labor to nail it, unfinished and unfloated and not taped, to the framing; (4) Electrical junction and circuit breaker boxes; (5) Electrical outlets and switches; (6) Elevators, dumbwaiters and related equipment, except for related equipment installed below the base flood elevation after September 30, 1987; (7) Fuel tanks and the fuel in them; (8) Furnaces and hot water heaters; (9) Heat pumps; (10) Nonflammable insulation in a basement; (11) Pumps and tanks used in solar energy systems; (12) Stairways and staircases attached to the building, not separated from it by elevated walkways; (13) Sump pumps; (14) Water softeners and the chemicals in them, water filters, and faucets installed as an integral part of the plumbing system; (15) Well water tanks and pumps; (16) Required utility connections for any item in this list; and (17) Footings, foundations, posts, pilings, piers, or other foundation walls and anchorage systems required to support a building. b. Clean-up.

**VII.R.3** · General Conditions · page 169

> *Loss Settlement*
>
> Special Loss Settlement a. The following loss settlement conditions apply to a single-family dwelling that: (1) is a manufactured or mobile home or a travel trailer, as defined in II.C.6.b and c; (2) is at least 16 feet wide when fully assembled and has an area of at least 600 square feet within its perimeter walls when fully assembled; and (3) is your principal residence as specified in R.1.a.1 above. b. If such a dwelling is totally destroyed or damaged to such an extent that, in our judgment, it is not economically feasible to repair, at least to its pre-damage condition, we will, at our discretion pay the least of the following amounts: (1) The lesser of the replacement cost of the dwelling or 1.5 times the actual cash value; or (2) The building limit of liability shown on your Declarations Page. c. If such a dwelling is partially damaged and, in our judgment, it is economically feasible to repair it to its pre-damage condition, we will settle the loss according to the Replacement Cost conditions in R.2 above.

## 16. Will it pay for sandbags I use to protect my house?

**III.C.2** · Property Insured · page 160

> *Coverage C—Other Coverages*
>
> Loss Avoidance Measures a. Sandbags, Supplies, and Labor (1) We will pay up to $1,000 for costs you incur to protect the insured building from a flood or imminent danger of flood, for the following: (a) Your reasonable expenses to buy: (i) Sandbags, including sand to fill them; (ii) Fill for temporary levees; (iii) Pumps; and (iv) Plastic sheeting and lumber used in connection with these items. (b) The value of work, at the Federal minimum wage, that you or a member of your household perform. (2) This coverage for Sandbags, Supplies, and Labor only applies if damage to insured property by or from flood is imminent and the threat of flood damage is apparent enough to lead a person of common prudence to anticipate flood damage. One of the following must also occur: (a) A general and temporary condition of flooding in the area near the described location must occur, even if the flood does not reach the building; or (b) A legally authorized official must issue an evacuation order or other civil order for the community in which the building is located calling for measures to preserve life and property from the peril of flood. This coverage does not increase the Coverage A or Coverage B limit of liability. b. Property Removed to Safety (1) We will pay up to $1,000 for the reasonable expenses you incur to move insured property to a place other than the described location that contains the property in order to protect it from flood or the imminent danger of flood. Reasonable expenses include the value of work, at the Federal minimum wage, you or a member of your household perform. (2) If you move insured property to a location other than the described location that contains the property in order to protect it from flood or the imminent danger of flood, we will cover such property while at that location for a period of 45 consecutive days from the date you begin to move it there. The personal property that is moved must be placed in a fully enclosed building or otherwise reasonably protected from the elements. (3) Any property removed, including a moveable home described in II.6.b and c, must be placed above ground level or outside of the special flood hazard area. (4) This coverage does not increase the Coverage A or Coverage B limit of liability.

**IV.12** · Property Not Insured · page 163

> *We do not insure any of the following:*
>
> Fences, retaining walls, seawalls, bulkheads, wharves, piers, bridges, and docks.

**III.D.1** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> General This policy pays you to comply with a State or local floodplain management law or ordinance affecting repair or reconstruction of a building suffering flood damage. Compliance activities eligible for payment are: elevation, floodproofing, relocation, or demolition (or any combination of these activities) of your building. Eligible floodproofing activities are limited to: a. Non-residential buildings. b. Residential buildings with basements that satisfy FEMA’s standards published in the Code of Federal Regulations [44 CFR 60.6(b) or (c)].

**III.B.8** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> Special Limits. We will pay no more than $2,500 for any one loss to one or more of the following kinds of personal property: a. Artwork, photographs, collectibles, or memorabilia, including but not limited to, porcelain or other figures, and sports cards; b. Rare books or autographed items; c. Jewelry, watches, precious and semi-precious stones, or articles of gold, silver, or platinum; d. Furs or any article containing fur that represents its principal value; or e. Personal property used in any business.

**I.C** · Agreement · page 156

> We will pay you for direct physical loss by or from flood to your insured property if you: Have paid the full amount due (including applicable premiums, surcharges, and fees); Comply with all terms and conditions of this policy; and Have furnished accurate information and statements.

## 17. What counts as a flood?

**II.B** · Definitions · page 156

> Flood, as used in this flood insurance policy, means: A general and temporary condition of partial or complete inundation of two or more acres of normally dry land area or of two or more properties (one of which is your property) from: a. Overflow of inland or tidal waters; b. Unusual and rapid accumulation or runoff of surface waters from any source; c. Mudflow. Collapse or subsidence of land along the shore of a lake or similar body of water as a result of erosion or undermining caused by waves or currents of water exceeding anticipated cyclical levels that result in a flood as defined in B.1.a above.

**II.C.4** · Definitions · page 157

> *The following are the other key definitions we use in this policy:*
>
> Base Flood. A flood having a one percent chance of being equaled or exceeded in any given year.

**V.C** · Exclusions · page 163

> We do not insure for loss to property caused directly by earth movement even if the earth movement is caused by flood. Some examples of earth movement that we do not cover are: Earthquake; Landslide; Land subsidence; Sinkholes; Destabilization or movement of land that results from accumulation of water in subsurface land area; or Gradual erosion. We do, however, pay for losses from mudflow and land subsidence as a result of erosion that are specifically insured under our definition of flood (see II.B.1.c and II.B.2).

**III.D.3** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> Eligibility a. A building insured under Coverage A— Building Property sustaining a loss caused by a flood as defined by this policy must: (1) Be a ‘‘repetitive loss building.’’ A repetitive loss building is one that meets the following conditions: (a) The building is insured by a contract of flood insurance issued under the NFIP. (b) The building has suffered flood damage on two occasions during a 10-year period which ends on the date of the second loss. (c) The cost to repair the flood damage, on average, equaled or exceeded 25 percent of the market value of the building at the time of each flood loss. (d) In addition to the current claim, the NFIP must have paid the previous qualifying claim, and the State or community must have a cumulative, substantial damage provision or repetitive loss provision in its floodplain management law or ordinance being enforced against the building; or (2) Be a building that has had flood damage in which the cost to repair equals or exceeds 50 percent of the market value of the building at the time of the flood. The State or community must have a substantial damage provision in its floodplain management law or ordinance being enforced against the building. b. This Coverage D pays you to comply with State or local floodplain management laws or ordinances that meet the minimum standards of the National Flood Insurance Program found in the Code of Federal Regulations at 44 CFR 60.3. We pay for compliance activities that exceed those standards under these conditions: (1) 3.a.1 above. (2) Elevation or floodproofing in any risk zone to preliminary or advisory base flood elevations provided by FEMA which the State or local government has adopted and is enforcing for flood-damaged buildings in such areas. (This includes compliance activities in B, C, X, or D zones which are being changed to zones with base flood elevations. This also includes compliance activities in zones where base flood elevations are being increased, and a flood-damaged building must comply with the higher advisory base flood elevation.) Increased Cost of Compliance coverage does not apply to situations in B, C, X, or D zones where the community has derived its own elevations and is enforcing elevation or floodproofing requirements for flood-damaged buildings to elevations derived solely by the community. (3) Elevation or floodproofing above the base flood elevation to meet State or local ‘‘free-board’’ requirements, i.e., that a building must be elevated above the base flood elevation. c. Under the minimum NFIP criteria at 44 CFR 60.3(b)(4), States and communities must require the elevation or floodproofing of buildings in unnumbered A zones to the base flood elevation where elevation data is obtained from a Federal, State, or other source. Such compliance activities are eligible for Coverage D. d. Coverage D will pay for the incremental cost, after demolition or relocation, of elevating or floodproofing a building during its rebuilding at the same or another site to meet State or local floodplain management laws or ordinances, subject to Coverage D Exclusion 5.g below. e. Coverage D will pay to bring a flood-damaged building into compliance with State or local floodplain management laws or ordinances even if the building had received a variance before the present loss from the applicable floodplain management requirements.

**II.C.14** · Definitions · page 157

> *The following are the other key definitions we use in this policy:*
>
> Direct Physical Loss By or From Flood. Loss or damage to insured property, directly caused by a flood. There must be evidence of physical changes to the property.

## 18. What does the policy mean by a basement?

**II.C.5** · Definitions · page 157

> *The following are the other key definitions we use in this policy:*
>
> Basement. Any area of a building, including any sunken room or sunken portion of a room, having its floor below ground level on all sides.

**II.C.16** · Definitions · page 157

> *The following are the other key definitions we use in this policy:*
>
> Elevated Building. A building that has no basement and that has its lowest elevated floor raised above ground level by foundation walls, shear walls, posts, piers, pilings, or columns.

**VII.R.5** · General Conditions · page 170

> *Loss Settlement*
>
> Amount of Insurance Required To determine the amount of insurance required for a dwelling immediately before the loss, we do not include the value of: a. Footings, foundations, piers, or any other structures or devices that are below the undersurface of the lowest basement floor and support all or part of the dwelling; b. Those supports listed in R.5.a above, that are below the surface of the ground inside the foundation walls if there is no basement; and c. Excavations and underground flues, pipes, wiring, and drains. Note: The Coverage D—Increased Cost of Compliance limit of liability is not included in the determination of the amount of insurance required.

**III.A.8** · Property Insured · page 159

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> Items of property below the lowest elevated floor of an elevated post-FIRM building located in Zones A1–A30, AE, AH, AR, AR/A, AR/AE, AR/AH, AR/A1–A30, V1–V30, or VE, or in a basement regardless of the zone. Coverage is limited to the following: a. Any of the following items, if installed in their functioning locations and, if necessary for operation, connected to a power source: (1) Central air conditioners; (2) Cisterns and the water in them; (3) Drywall for walls and ceilings in a basement and the cost of labor to nail it, unfinished and unfloated and not taped, to the framing; (4) Electrical junction and circuit breaker boxes; (5) Electrical outlets and switches; (6) Elevators, dumbwaiters and related equipment, except for related equipment installed below the base flood elevation after September 30, 1987; (7) Fuel tanks and the fuel in them; (8) Furnaces and hot water heaters; (9) Heat pumps; (10) Nonflammable insulation in a basement; (11) Pumps and tanks used in solar energy systems; (12) Stairways and staircases attached to the building, not separated from it by elevated walkways; (13) Sump pumps; (14) Water softeners and the chemicals in them, water filters, and faucets installed as an integral part of the plumbing system; (15) Well water tanks and pumps; (16) Required utility connections for any item in this list; and (17) Footings, foundations, posts, pilings, piers, or other foundation walls and anchorage systems required to support a building. b. Clean-up.

**II.C.13** · Definitions · page 157

> *The following are the other key definitions we use in this policy:*
>
> Described Location. The location where the insured building(s) or personal property are found. The described location is shown on the Declarations Page.

## 19. Do my house and my belongings have separate deductibles?

**VI.C** · Deductibles · page 164

> The deductible does NOT apply to: III.C.2. Loss Avoidance Measures; III.C.3. Condominium Loss Assessments; or III.D. Increased Cost of Compliance.

**VI.B** · Deductibles · page 164

> In each loss from flood, separate deductibles apply to the building and personal property insured by this policy.

**VI.A** · Deductibles · page 164

> When a loss is insured under this policy, we will pay only that part of the loss that exceeds your deductible amount, subject to the limit of liability that applies. The deductible amount is shown on the Declarations Page. However, when a building under construction, alteration, or repair does not have at least two rigid exterior walls and a fully secured roof at the time of loss, your deductible amount will be two times the deductible that would otherwise apply to a completed building.

**III.B.4** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> Coverage for personal property includes the following property, subject to B.1 above, which is insured under Coverage B only: a. Air conditioning units, portable or window type; b. Carpets, not permanently installed, over unfinished flooring; c. Carpets over finished flooring; d. Clothes washers and dryers; e. ‘‘Cook-out’’ grills; f. Food freezers, other than walk-in, and food in any freezer; and g. Portable microwave ovens and portable dishwashers.

**III.C.3** · Property Insured · page 160

> *Coverage C—Other Coverages*
>
> Condominium Loss Assessments a. Subject to III.C.3.b below, if this policy insures a condominium unit, we will pay, up to the Coverage A limit of liability, your share of loss assessments charged against you by the condominium association in accordance with the condominium association’s articles of association, declarations and your deed. The assessment must be made because of direct physical loss by or from flood during the policy term, to the unit or to the common elements of the NFIP insured condominium building in which this unit is located. b. We will not pay any loss assessment: (1) Charged against you and the condominium association by any governmental body; (2) That results from a deductible under the insurance purchased by the condominium association insuring common elements; (3) That results from a loss to personal property, including contents of a condominium building; (4) In which the total payment combined under all policies exceeds the maximum amount of coverage available under the Act for a single unit in a condominium building where the unit is insured under both a Dwelling Policy and a RCBAP; or (5) On any item of damage that has already been paid under a RCBAP where a single unit in a condominium building is insured by both a Dwelling Policy and a RCBAP. c. Condominium Loss Assessment coverage does not increase the Coverage A Limit of Liability and is subject to the maximum coverage limits available for a single-family dwelling under the Act, payable between all policies issued and covering the unit, under the Act.

## 20. How long do I have to send a proof of loss?

**VII.J.2** · General Conditions · page 166

> *Loss Payment*
>
> If we reject your proof of loss in whole or in part you may: a. Accept our denial of your claim; b. Exercise your rights under this policy; or c. File an amended proof of loss as long as it is filed within 60 days of the date of the loss.

**VII.H.3** · General Conditions · page 166

> *Our Options After a Loss Options we may, in our sole discretion, exercise after loss include the following:*
>
> If we give you written notice within 30 days after we receive your signed, sworn proof of loss, we may: a. Repair, rebuild, or replace any part of the lost, damaged, or destroyed property with material or property of like kind and quality or its functional equivalent; and b. Take all or any part of the damaged property at the value that we agree upon or its appraised value.

**VII.G.7** · General Conditions · page 166

> *Requirements in Case of Loss In case of a flood loss to insured property, you must:*
>
> The insurance adjuster whom we hire to investigate your claim may furnish you with a proof of loss form, and she or he may help you complete it. However, this is a matter of courtesy only, and you must still send us a proof of loss within 60 days after the loss even if the adjuster does not furnish the form or help you complete it.

**VII.J.1** · General Conditions · page 166

> *Loss Payment*
>
> We will adjust all losses with you. We will pay you unless some other person or entity is named in the policy or is legally entitled to receive payment. Loss will be payable 60 days after we receive your proof of loss (or within 90 days after the insurance adjuster files the adjuster’s report signed and sworn to by you in lieu of a proof of loss) and: a. We reach an agreement with you; b. There is an entry of a final judgment; or c. There is a filing of an appraisal award with us, as provided in VII.M.

**VII.G.4** · General Conditions · page 166

> *Requirements in Case of Loss In case of a flood loss to insured property, you must:*
>
> Within 60 days after the loss, send us a proof of loss, which is your statement of the amount you are claiming under the policy signed and sworn to by you, and which furnishes us with the following information: a. The date and time of loss; b. A brief explanation of how the loss happened; c. Your interest (for example, ‘‘owner’’) and the interest, if any, of others in the damaged property; d. Details of any other insurance that may cover the loss; e. Changes in title or occupancy of the insured property during the term of the policy; f. Specifications of damaged buildings and detailed repair estimates; g. Names of mortgagees or anyone else having a lien, charge, or claim against the insured property; h. Details about who occupied any insured building at the time of loss and for what purpose; and i. The inventory of damaged personal property described in G.3 above.

## 21. Can I give my damaged property to the insurer and claim its full value?

**VII.L** · General Conditions · page 167

> Salvage We may permit you to keep damaged property insured under this policy after a loss, and we will reduce the amount of the loss proceeds payable to you under the policy by the value of the salvage.

**VII.G.4** · General Conditions · page 166

> *Requirements in Case of Loss In case of a flood loss to insured property, you must:*
>
> Within 60 days after the loss, send us a proof of loss, which is your statement of the amount you are claiming under the policy signed and sworn to by you, and which furnishes us with the following information: a. The date and time of loss; b. A brief explanation of how the loss happened; c. Your interest (for example, ‘‘owner’’) and the interest, if any, of others in the damaged property; d. Details of any other insurance that may cover the loss; e. Changes in title or occupancy of the insured property during the term of the policy; f. Specifications of damaged buildings and detailed repair estimates; g. Names of mortgagees or anyone else having a lien, charge, or claim against the insured property; h. Details about who occupied any insured building at the time of loss and for what purpose; and i. The inventory of damaged personal property described in G.3 above.

**VII.O** · General Conditions · page 167

> Suit Against Us You may not sue us to recover money under this policy unless you have complied with all the requirements of the policy. If you do sue, you must start the suit within one year after the date of the written denial of all or part of the claim, and you must file the suit in the United States District Court of the district in which the insured property was located at the time of loss. This requirement applies to any claim that you may have under this policy and to any dispute that you may have arising out of the handling of any claim under the policy.

**I.C** · Agreement · page 156

> We will pay you for direct physical loss by or from flood to your insured property if you: Have paid the full amount due (including applicable premiums, surcharges, and fees); Comply with all terms and conditions of this policy; and Have furnished accurate information and statements.

**III.A.1** · Property Insured · page 158

> *Coverage A—Building Property We insure against direct physical loss by or from flood to:*
>
> The dwelling at the described location, or for a period of 45 days at another location as set forth in III.C.2.b, Property Removed to Safety.

## 22. If I cancel the policy, do I get a refund?

**VIII.B.2** · Policy Nullification, Cancellation, and Non-Renewal · page 170

> *Policy Nullification for Reasons Other Than Fraud*
>
> In such cases, you will be entitled to a full refund of all premium, fees, and surcharges received. However, if a claim was paid for a policy that is void, the claim payment must be returned to FEMA or offset from the premiums to be refunded before the refund will be processed.

**VIII.C** · Policy Nullification, Cancellation, and Non-Renewal · page 170

> Cancellation of the Policy by You You may cancel this policy in accordance with the terms and conditions of this policy and the applicable rules and regulations of the NFIP. If you cancel this policy, you may be entitled to a full or partial refund of premium, surcharges, or fees under the terms and conditions of this policy and the applicable rules and regulations of the NFIP.

**VIII.D.1** · Policy Nullification, Cancellation, and Non-Renewal · page 170

> *Cancellation of the Policy by Us*
>
> Cancellation for Underpayment of Amounts Owed on Policy. This policy will be cancelled, pursuant to VII.D.2, if it is determined that the premium amount you paid is not sufficient to buy any amount of coverage, and you do not pay the additional amount of premium owed to increase the coverage to the originally requested amount within the required time period.

**VIII.D.3** · Policy Nullification, Cancellation, and Non-Renewal · page 171

> *Cancellation of the Policy by Us*
>
> Cancellation of Duplicate Policies a. Except as allowed under Article I.G, your property may not be insured by more than one NFIP policy, and payment for damages to your property will only be made under one policy. b. Except as allowed under Article I.G, if the property is insured by more than one NFIP policy, we will cancel all but one of the policies. The policy, or policies, will be selected for cancellation in accordance with 44 CFR 62.5 and the applicable rules and guidance of the NFIP. c. If this policy is cancelled pursuant to VIII.D.3.b, you may be entitled to a full or partial refund of premium, surcharges, or fees under the terms and conditions of this policy and the applicable rules and regulations of the NFIP.

**VIII.D.2** · Policy Nullification, Cancellation, and Non-Renewal · page 170

> *Cancellation of the Policy by Us*
>
> Cancellation Due to Lack of an Insurable Interest. a. If you no longer have an insurable interest in the insured property, we will cancel this policy. You will cease to have an insurable interest if: (1) For building coverage, the building was sold, destroyed, or removed. (2) For contents coverage, the contents were sold or transferred ownership, or the contents were completely removed from the described location. b. If your policy is cancelled for this reason, you may be entitled to a partial refund of premium under the applicable rules and regulations of the NFIP.

## 23. How much will my premium cost next year?

**VII.D.2** · General Conditions · page 164

> *Insufficient Premium or Rating Information*
>
> Reforming the Policy with Reduced Coverage. Except as otherwise provided in VII.D.1, if the premium we received from you was not sufficient to buy the kinds and amounts of coverage you requested, we will provide only the kinds and amounts of coverage that can be purchased for the premium payment we received. a. For the purpose of determining whether your premium payment is sufficient to buy the kinds and amounts of coverage you requested, we will first deduct the costs of all applicable fees and surcharges. b. If the amount paid, after deducting the costs of all applicable fees and surcharges, is not sufficient to buy any amount of coverage, your payment will be refunded. Unless the policy is reformed to increase the coverage amount to the amount originally requested pursuant to VII.D.3, this policy will be cancelled, and no claims will be paid under this policy. c. Coverage limits on the reformed policy will be based upon the amount of premium submitted per type of coverage, but will not exceed the amount originally requested.

**VII.D.3** · General Conditions · page 165

> *Insufficient Premium or Rating Information*
>
> Discovery of Insufficient Premium or Rating Information. If we discover that your premium payment was not sufficient to buy the requested amount of coverage, the policy will be reformed as described in VII.D.2. You have the option of increasing the amount of coverage resulting from this reformation to the amount you requested as follows: a. Insufficient Premium. If we discover that your premium payment was not sufficient to buy the requested amount of coverage, we will send you, and any mortgagee or trustee known to us, a bill for the required additional premium for the current policy term (or that portion of the current policy term following any endorsement changing the amount of coverage). If it is discovered that the initial amount charged to you for any fees or surcharges is incorrect, the difference will be added or deducted, as applicable, to the total amount in this bill. (1) If you or the mortgagee or trustee pays the additional premium amount due within 30 days from the date of our bill, we will reform the policy to increase the amount of coverage to the originally requested amount, effective to the beginning of the current policy term (or subsequent date of any endorsement changing the amount of coverage). (2) If you or the mortgagee or trustee do not pay the additional amount due within 30 days of the date of our bill, any flood insurance claim will be settled based on the reduced amount of coverage. (3) As applicable, you have the option of paying all or part of the amount due out of a claim payment based on the originally requested amount of coverage. b. Insufficient Rating Information. If we determine that the rating information we have is insufficient and prevents us from calculating the additional premium, we will ask you to send the required information. You must submit the information within 60 days of our request. (1) If we receive the information within 60 days of our request, we will determine the amount of additional premium for the current policy term, and follow the procedure in VII.D.3.a above. (2) If we do not receive the information within 60 days of our request, no claims will be paid until the requested information is provided. Coverage will be limited to the amount of coverage that can be purchased for the payments we received, as determined when the requested information is provided.

**III.D.2** · Property Insured · page 161

> *Coverage D—Increased Cost of Compliance*
>
> Limit of Liability We will pay you up to $30,000 under this Coverage D—Increased Cost of Compliance, which only applies to policies with building coverage (Coverage A). Our payment of claims under Coverage D is in addition to the amount of coverage which you selected on the application and which appears on the Declarations Page. But the maximum you can collect under this policy for both Coverage A—Building Property and Coverage D—Increased Cost of Compliance cannot exceed the maximum permitted under the Act. We do not charge a separate deductible for a claim under Coverage D.

**III.B.8** · Property Insured · page 159

> *Coverage B—Personal Property*
>
> Special Limits. We will pay no more than $2,500 for any one loss to one or more of the following kinds of personal property: a. Artwork, photographs, collectibles, or memorabilia, including but not limited to, porcelain or other figures, and sports cards; b. Rare books or autographed items; c. Jewelry, watches, precious and semi-precious stones, or articles of gold, silver, or platinum; d. Furs or any article containing fur that represents its principal value; or e. Personal property used in any business.

**VII.E.2** · General Conditions · page 165

> *Policy Renewal*
>
> We must receive the payment of the appropriate renewal premium within 30 days of the expiration date.

## 24. What phone number do I call to report a claim?

**VII.D.3** · General Conditions · page 165

> *Insufficient Premium or Rating Information*
>
> Discovery of Insufficient Premium or Rating Information. If we discover that your premium payment was not sufficient to buy the requested amount of coverage, the policy will be reformed as described in VII.D.2. You have the option of increasing the amount of coverage resulting from this reformation to the amount you requested as follows: a. Insufficient Premium. If we discover that your premium payment was not sufficient to buy the requested amount of coverage, we will send you, and any mortgagee or trustee known to us, a bill for the required additional premium for the current policy term (or that portion of the current policy term following any endorsement changing the amount of coverage). If it is discovered that the initial amount charged to you for any fees or surcharges is incorrect, the difference will be added or deducted, as applicable, to the total amount in this bill. (1) If you or the mortgagee or trustee pays the additional premium amount due within 30 days from the date of our bill, we will reform the policy to increase the amount of coverage to the originally requested amount, effective to the beginning of the current policy term (or subsequent date of any endorsement changing the amount of coverage). (2) If you or the mortgagee or trustee do not pay the additional amount due within 30 days of the date of our bill, any flood insurance claim will be settled based on the reduced amount of coverage. (3) As applicable, you have the option of paying all or part of the amount due out of a claim payment based on the originally requested amount of coverage. b. Insufficient Rating Information. If we determine that the rating information we have is insufficient and prevents us from calculating the additional premium, we will ask you to send the required information. You must submit the information within 60 days of our request. (1) If we receive the information within 60 days of our request, we will determine the amount of additional premium for the current policy term, and follow the procedure in VII.D.3.a above. (2) If we do not receive the information within 60 days of our request, no claims will be paid until the requested information is provided. Coverage will be limited to the amount of coverage that can be purchased for the payments we received, as determined when the requested information is provided.

**VII.O** · General Conditions · page 167

> Suit Against Us You may not sue us to recover money under this policy unless you have complied with all the requirements of the policy. If you do sue, you must start the suit within one year after the date of the written denial of all or part of the claim, and you must file the suit in the United States District Court of the district in which the insured property was located at the time of loss. This requirement applies to any claim that you may have under this policy and to any dispute that you may have arising out of the handling of any claim under the policy.

**VII.G.9** · General Conditions · page 166

> *Requirements in Case of Loss In case of a flood loss to insured property, you must:*
>
> At our option, we may accept the adjuster’s report of the loss instead of your proof of loss. The adjuster’s report will include information about your loss and the damages you sustained. You must sign the adjuster’s report. At our option, we may require you to swear to the report.

**VII.G.4** · General Conditions · page 166

> *Requirements in Case of Loss In case of a flood loss to insured property, you must:*
>
> Within 60 days after the loss, send us a proof of loss, which is your statement of the amount you are claiming under the policy signed and sworn to by you, and which furnishes us with the following information: a. The date and time of loss; b. A brief explanation of how the loss happened; c. Your interest (for example, ‘‘owner’’) and the interest, if any, of others in the damaged property; d. Details of any other insurance that may cover the loss; e. Changes in title or occupancy of the insured property during the term of the policy; f. Specifications of damaged buildings and detailed repair estimates; g. Names of mortgagees or anyone else having a lien, charge, or claim against the insured property; h. Details about who occupied any insured building at the time of loss and for what purpose; and i. The inventory of damaged personal property described in G.3 above.

**VII.H.1** · General Conditions · page 166

> *Our Options After a Loss Options we may, in our sole discretion, exercise after loss include the following:*
>
> At such reasonable times and places that we may designate, you must: a. Show us or our representative the damaged property; b. Submit to examination under oath, while not in the presence of another insured, and sign the same; and c. Permit us to examine and make extracts and copies of: (1) Any policies of property insurance insuring you against loss and the deed establishing your ownership of the insured real property; (2) Condominium association documents including the Declarations of the condominium, its Articles of Association or Incorporation, Bylaws, rules and regulations, and other relevant documents if you are a unit owner in a condominium building; and (3) All books of accounts, bills, invoices and other vouchers, or certified copies pertaining to the damaged property if the originals are lost.

## 25. How do I add a new driver to my car insurance?

**VII.D.3** · General Conditions · page 165

> *Insufficient Premium or Rating Information*
>
> Discovery of Insufficient Premium or Rating Information. If we discover that your premium payment was not sufficient to buy the requested amount of coverage, the policy will be reformed as described in VII.D.2. You have the option of increasing the amount of coverage resulting from this reformation to the amount you requested as follows: a. Insufficient Premium. If we discover that your premium payment was not sufficient to buy the requested amount of coverage, we will send you, and any mortgagee or trustee known to us, a bill for the required additional premium for the current policy term (or that portion of the current policy term following any endorsement changing the amount of coverage). If it is discovered that the initial amount charged to you for any fees or surcharges is incorrect, the difference will be added or deducted, as applicable, to the total amount in this bill. (1) If you or the mortgagee or trustee pays the additional premium amount due within 30 days from the date of our bill, we will reform the policy to increase the amount of coverage to the originally requested amount, effective to the beginning of the current policy term (or subsequent date of any endorsement changing the amount of coverage). (2) If you or the mortgagee or trustee do not pay the additional amount due within 30 days of the date of our bill, any flood insurance claim will be settled based on the reduced amount of coverage. (3) As applicable, you have the option of paying all or part of the amount due out of a claim payment based on the originally requested amount of coverage. b. Insufficient Rating Information. If we determine that the rating information we have is insufficient and prevents us from calculating the additional premium, we will ask you to send the required information. You must submit the information within 60 days of our request. (1) If we receive the information within 60 days of our request, we will determine the amount of additional premium for the current policy term, and follow the procedure in VII.D.3.a above. (2) If we do not receive the information within 60 days of our request, no claims will be paid until the requested information is provided. Coverage will be limited to the amount of coverage that can be purchased for the payments we received, as determined when the requested information is provided.

**IV.5** · Property Not Insured · page 162

> *We do not insure any of the following:*
>
> Self-propelled vehicles or machines, including their parts and equipment. However, we do cover self-propelled vehicles or machines not licensed for use on public roads that are: a. Used mainly to service the described location; or b. Designed and used to assist handicapped persons, while the vehicles or machines are inside a building at the described location.

**IX** · Liberalization Clause · page 171

> If we make a change that broadens your coverage under this edition of our policy, but does not require any additional premium, then that change will automatically apply to your insurance as of the date we implement the change, provided that this implementation date falls within 60 days before or during the policy term stated on the Declarations Page.

**VII.D.2** · General Conditions · page 164

> *Insufficient Premium or Rating Information*
>
> Reforming the Policy with Reduced Coverage. Except as otherwise provided in VII.D.1, if the premium we received from you was not sufficient to buy the kinds and amounts of coverage you requested, we will provide only the kinds and amounts of coverage that can be purchased for the premium payment we received. a. For the purpose of determining whether your premium payment is sufficient to buy the kinds and amounts of coverage you requested, we will first deduct the costs of all applicable fees and surcharges. b. If the amount paid, after deducting the costs of all applicable fees and surcharges, is not sufficient to buy any amount of coverage, your payment will be refunded. Unless the policy is reformed to increase the coverage amount to the amount originally requested pursuant to VII.D.3, this policy will be cancelled, and no claims will be paid under this policy. c. Coverage limits on the reformed policy will be based upon the amount of premium submitted per type of coverage, but will not exceed the amount originally requested.

**II.A** · Definitions · page 156

> In this policy, ‘‘you’’ and ‘‘your’’ refer to the named insured(s) shown on the Declarations Page of this policy and the spouse of the named insured, if a resident of the same household. Insured(s) also includes: Any mortgagee and loss payee named in the Application and Declarations Page, as well as any other mortgagee or loss payee determined to exist at the time of loss, in the order of precedence. ‘‘We,’’ ‘‘us,’’ and ‘‘our’’ refer to the insurer. Some definitions are complex because they are provided as they appear in the law or regulations, or result from court cases.

## 26. What is the capital of France?

## 27. Does my health insurance cover dental work?

**VII.D.2** · General Conditions · page 164

> *Insufficient Premium or Rating Information*
>
> Reforming the Policy with Reduced Coverage. Except as otherwise provided in VII.D.1, if the premium we received from you was not sufficient to buy the kinds and amounts of coverage you requested, we will provide only the kinds and amounts of coverage that can be purchased for the premium payment we received. a. For the purpose of determining whether your premium payment is sufficient to buy the kinds and amounts of coverage you requested, we will first deduct the costs of all applicable fees and surcharges. b. If the amount paid, after deducting the costs of all applicable fees and surcharges, is not sufficient to buy any amount of coverage, your payment will be refunded. Unless the policy is reformed to increase the coverage amount to the amount originally requested pursuant to VII.D.3, this policy will be cancelled, and no claims will be paid under this policy. c. Coverage limits on the reformed policy will be based upon the amount of premium submitted per type of coverage, but will not exceed the amount originally requested.

**I.G** · Agreement · page 156

> A Dwelling Form policy with building coverage may be issued to a unit owner in a condominium building that is also insured under a Residential Condominium Building Association Policy (RCBAP). However, no more than $250,000 may be paid in combined benefits for a single unit under the Dwelling Form policy and the RCBAP. We will only pay for damage once. Items of damage paid for under an RCBAP cannot also be claimed under the Dwelling Form policy.

**IX** · Liberalization Clause · page 171

> If we make a change that broadens your coverage under this edition of our policy, but does not require any additional premium, then that change will automatically apply to your insurance as of the date we implement the change, provided that this implementation date falls within 60 days before or during the policy term stated on the Declarations Page.

**VII.I** · General Conditions · page 166

> No Benefit to Bailee No person or organization, other than you, having custody of insured property will benefit from this insurance.

**III.C.1** · Property Insured · page 160

> *Coverage C—Other Coverages*
>
> Debris Removal a. We will pay the expense to remove non-owned debris that is on or in insured property and debris of insured property anywhere. b. If you or a member of your household perform the removal work, the value of your work will be based on the Federal minimum wage. c. This coverage does not increase the Coverage A or Coverage B limit of liability.
