import json,glob,os,re,sys
DA='/Users/balupton/Projects/vibes/democratic-ai'
T='/Users/balupton/Projects/vibes/democratic-analysis/trials/commons-licensing'
hf=json.load(open(T+'/hf-meta.json'))
cards={}
for d in glob.glob(DA+'/data/raw/hf/model-cards/*'):
    fs=sorted(glob.glob(d+'/*.md'))
    if fs: cards[os.path.basename(d)]=fs[-1]
def card_lname(m):
    hfname=m['access'].get('hugging_face') or ''
    k=re.sub('[^a-z0-9]+','-',hfname.lower()).strip('-') if hfname else ''
    p=cards.get(k)
    if not p: return ''
    t=open(p,encoding='utf-8',errors='replace').read()
    fm=t.split('---',2)[1] if t.startswith('---') else ''
    mm=re.search(r'license_name:\s*(.+)',fm)
    return mm.group(1).strip().strip('"\'') if mm else ''

def cls(commons, license_id, adaptation='allowed', commercial='allowed', share_alike='none', reciprocity='none', actor_gate='none', market_gate='none', evidence=None):
    return {
        'commons_licensed': bool(commons),
        'license_id': license_id,
        'adaptation': adaptation,
        'commercial_downstream': commercial,
        'share_alike': share_alike,
        'reciprocity': reciprocity,
        'actor_gate': actor_gate,
        'market_gate': market_gate,
        'evidence': evidence or [],
    }

STD = {
 'apache-2.0': ('Apache-2.0', 'Apache-2.0 §§2–4 grant royalty-free use, copy, modify, distribute and sublicense; §5 requires no fee; https://www.apache.org/licenses/LICENSE-2.0'),
 'mit': ('MIT', 'MIT grants free use, copy, modify, merge, publish, distribute, sublicense and sell; https://opensource.org/license/mit'),
 'cc-by-4.0': ('CC-BY-4.0', 'CC BY 4.0 grants free use, copy, adaptation and redistribution with attribution; https://creativecommons.org/licenses/by/4.0/'),
 'cc-by-sa-4.0': ('CC-BY-SA-4.0', 'CC BY-SA 4.0 grants free use, copy, adaptation and redistribution with attribution and share-alike; https://creativecommons.org/licenses/by-sa/4.0/'),
 'cc-by-nc-4.0': ('CC-BY-NC-4.0', 'CC BY-NC 4.0 grants free non-commercial use, copy, adaptation and redistribution; commercial permission is a tag; https://creativecommons.org/licenses/by-nc/4.0/'),
 'cc-by-nc-sa-4.0': ('CC-BY-NC-SA-4.0', 'CC BY-NC-SA 4.0 grants free non-commercial use, copy, adaptation and redistribution with attribution and share-alike; https://creativecommons.org/licenses/by-nc-sa/4.0/'),
 'cc-by-nc-nd-4.0': ('CC-BY-NC-ND-4.0', 'CC BY-NC-ND 4.0 grants free non-commercial use, copy and redistribution with attribution; adaptation is restricted; https://creativecommons.org/licenses/by-nc-nd/4.0/'),
 'gpl-3.0': ('GPL-3.0', 'GPL-3.0 grants royalty-free run, copy, modify and redistribute with strong share-alike; https://www.gnu.org/licenses/gpl-3.0.html'),
 'openmdw-1.1': ('OpenMDW-1.1', 'OpenMDW-1.1 permits use, copy, modification and distribution free of charge, retaining the agreement and notices; no fee or royalty; https://openmdw.ai/license/1-1/'),
}

# Custom licence classifications keyed by (org, license_name_substring) or org fallback.
# evidence entries include the licence URL and clause summary.
def custom(m, lname):
    org=m['organization']; lid=m['license']['id']; url=m['license'].get('url','')
    hfname=m['access'].get('hugging_face') or ''
    lname=(lname or '').strip().strip('"').lower()
    # Liquid AI LFM 1.0
    if org=='liquid-ai' and lname=='lfm1.0':
        return cls(True,'LFM-1.0',commercial='restricted',evidence=['LFM 1.0 §2–§5: perpetual, irrevocable, royalty-free copyright/patent grant to reproduce, modify and distribute; §5 commercial use is not licensed above the US$10M annual-revenue threshold; https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B/blob/main/LICENSE'])
    # Mistral
    if org=='mistral':
        if 'mistral-5-ecosystem' in lname:
            return cls(True,'Mistral-5-Ecosystem-Open-Weight-License',commercial='restricted',market_gate='competing-use',evidence=['Mistral 5 Ecosystem Open-Weight License §1–2: MIT-modified free use/copy/modify/distribute/sub-license; §2 requires a separate commercial license for a Model-as-a-Service business or >US$1B annual revenue; https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md'])
        return cls(True,'Mistral-Modified-MIT',commercial='restricted',evidence=['Mistral Modified MIT LICENSE §1–2: free use, copy, modify, merge, publish, distribute and sublicense; §2 excludes companies/employers with >US$20M global consolidated monthly revenue; https://huggingface.co/mistralai/Timestral-5M/blob/main/LICENSE'])
    # Fish Audio: explicitly revocable
    if org=='fishaudio' or lname.startswith('fish-audio-community'):
        return cls(False,'Fish-Audio-Community-License-1.1',commercial='restricted',actor_gate='rule-description: voice-cloning consent and watermark restrictions',market_gate='competing-use',evidence=['Fish Audio Community License §II–III grants a “revocable and royalty-free limited license”; termination §IV(f) does not preserve compliant downstream recipients; hosted services require a separate license and §IV(b) forbids training competing speech models; https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE'])
    # Desert Ant Labs: source-available SDK, object-only kernels, mutable Terms, Production API key/fees
    if org=='desert-ant-labs':
        return cls(False,'LicenseRef-DAL-Source-Available-1.3',commercial='restricted',share_alike='custom',reciprocity='other',evidence=['Desert Ant Labs Source-Available License v1.3: compiled kernels are object-code only and not source-available; Models may only be loaded through the Desert Ant SDK/CLI; Terms change from time to time; Production Use requires an API key from an Account or an offline license, with fees above the free tier; https://license.desertant.com/'])
    # WebAI non-commercial
    if org=='webai':
        return cls(True,'webAI-Non-Commercial-License-1.0',commercial='prohibited',evidence=['webAI Non-Commercial License v1.0 §2.1/§3.1/§3.3: perpetual, worldwide, royalty-free copyright license to use, reproduce, modify, sublicense and distribute; §3.3 limits use to non-commercial research and education; §3.6 terminates on breach; https://huggingface.co/webAI-Official/Parakeet-Air/blob/main/LICENSE.md'])
    # Amazon Ergo
    if org=='amazon-fmr':
        return cls(True,'Amazon-Ergo-Open-Weights-License',commercial='restricted',actor_gate='rule-description: Acceptable Use Policy',market_gate='competing-use',evidence=['Amazon Ergo Open-Weights License: free permission to use, run, deploy, copy, fine-tune, modify, publish, distribute, sublicense and sell; §3 requires a separate agreement only for a Model-as-a-Service business above US$20M revenue; Exhibit A acceptable-use policy; https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md'])
    # Boson Higgs Audio 2
    if org=='boson-ai':
        return cls(True,'Boson-Higgs-Audio-2-Community-License',commercial='restricted',actor_gate='rule-description: Meta Llama 3 Acceptable Use Policy',market_gate='competing-use',evidence=['Boson Higgs Audio 2 Community License §1: non-exclusive, worldwide, royalty-free license to use, reproduce, distribute, copy, modify and create derivatives; §1.b.v forbids using materials to improve another LLM; §2 needs an expanded license above 100,000 annual active users; https://huggingface.co/bosonai/higgs-audio-v2-tokenizer/blob/main/LICENSE'])
    # Edge0 Audio8 community
    if org=='edge0-ai' or lname.startswith('audio8-community'):
        return cls(True,'Audio8-Community-License-1.0',commercial='restricted',actor_gate='rule-description: responsible-use and no-impersonation conditions',evidence=['Audio8 Community License v1.0 §2.1 grants a worldwide, non-exclusive, royalty-free, perpetual license to use, reproduce, modify and redistribute for non-commercial use; §2.2 allows commercial use only below US$2M annual revenue; §3 attribution/responsible use; https://huggingface.co/Audio8/Audio8-TTS-Preview-0.1b/blob/main/LICENSE'])
    # Thinkcat non-commercial
    if org=='thinkcat-labs':
        return cls(True,'Thinkcat-Non-Commercial-Model-License-1.0',commercial='prohibited',market_gate='competing-use',actor_gate='rule-description: no hosted/API/SaaS or competing-model use',evidence=['Thinkcat Non-Commercial Model License v1.0 §2(a): worldwide, royalty-free, irrevocable (except breach) license to access, use, copy, modify and create Derivatives for non-commercial purposes and distribute under §4; §3 forbids commercial/production and hosted/API/SaaS use; https://huggingface.co/Thinkcat-Labs/Thinkcat/blob/main/LICENSE'])
    # Underdog No Anthropic License
    if org=='underdog-ai' or lname=='no-anthropic-license-v1.0':
        return cls(True,'No-Anthropic-License-1.0',actor_gate='rule-description: No Anthropic (Anthropic and subsidiaries may not use or integrate)',evidence=['No Anthropic License v1.0 (Apache-2.0 modified): royalty-free use, reproduction and distribution; §11 excludes Anthropic and its subsidiaries; §10 requires model attribution; https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B/blob/main/LICENSE-NAL.txt'])
    # Software Mansion AI License
    if org=='software-mansion':
        return cls(True,'Software-Mansion-AI-License-1.0',commercial='restricted',evidence=['Software Mansion AI License 1.0 (Apache-2.0 modified): worldwide, non-exclusive, no-charge, royalty-free copyright/patent license to reproduce, prepare derivatives and distribute; §10 restricts Commercial Use by Restricted Entities above the revenue threshold; §12 termination for breach with cure; https://ai.swmansion.com/license/v1.0'])
    # StepFun
    if org=='stepfun':
        return cls(True,'StepFun-Model-License-1.0',commercial='restricted',market_gate='competing-use',evidence=['StepFun Model License 1.0 §1: perpetual, worldwide, non-exclusive, no-charge, royalty-free license to use, copy, distribute, sublicense, modify and create derivatives; §2(c) requires a separate commercial license for hardware vendors and MaaS businesses above US$20M revenue; §5 termination for breach with compliant recipients surviving; https://huggingface.co/stepfun-ai/Step-5-Preview/blob/main/LICENSE.txt'])
    # Tencent Hy License (Apache-2.0 + commercial terms)
    if org=='tencent' and ('hy' in lname or 'tencent' in lname or lname==''):
        return cls(True,'Tencent-Hy-License',commercial='restricted',market_gate='competing-use',evidence=['Tencent Hy License §2–§4 (Apache-2.0 style): perpetual, worldwide, non-exclusive, no-charge, royalty-free copyright/patent license to reproduce, modify and distribute; §10 requires a separate license for MaaS businesses above US$50M revenue or products above 100M monthly active users; https://huggingface.co/tencent/Hy4-flash-base/blob/main/LICENSE'])
    # Qwen
    if org=='qwen':
        if lname=='qwen-research':
            return cls(True,'Qwen-Research-License-Agreement',commercial='prohibited',evidence=['Qwen Research License Agreement §2–§3: worldwide, non-exclusive, royalty-free limited license to use, reproduce, distribute, copy and modify for non-commercial purposes only; §7 termination for breach; https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/blob/main/LICENSE'])
        if lname=='qwen3.8-max':
            return cls(True,'Qwen3.8-Max-License',commercial='restricted',market_gate='competing-use',evidence=['Qwen3.8-Max License §1–2: free use, copy, modify, merge, publish, distribute, sublicense and sell; §1 UI attribution above 100M MAU or US$20M monthly revenue; §2 separate license for MaaS/AI Work Assistant above US$50M revenue; https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B/blob/main/LICENSE'])
        return cls(True,'Qwen-Community-1.0',commercial='allowed',evidence=['Qwen Community License 1.0: free use, copy, modify, merge, publish, distribute, sublicense, sell, deploy, host and fine-tune; §1 attribution condition above 100M MAU or US$20M monthly revenue; https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE'])
    # MiniMax
    if org=='minimax':
        if lname=='minimax-h3-community-license-agreement' or lname=='minimax-h3-community-license' or lname=='minimax-h3-image-community-license-agreement':
            return cls(True,'MiniMax-H3-Community-License',commercial='restricted',actor_gate='rule-description: excluded territories EU, UK, Republic of Korea, USA; Acceptable Use Policy',evidence=['MiniMax H3 Community License Agreement §II: non-exclusive, royalty-free limited license to use, reproduce, distribute, create derivatives and modify; §III.1 requires separate authorization for commercial products above US$20M yearly revenue; §V/Exhibit A; §I defines Excluded Territories (EU, UK, Republic of Korea, USA); https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE'])
        if lname=='minimax-community' or lname=='minimax-community-1.0' or lname=='minimax-m3':
            return cls(True,'MiniMax-Community-License',commercial='restricted',actor_gate='rule-description: Appendix prohibited uses',evidence=['MiniMax Community License: free use, copy, modify, merge, publish, distribute, sublicense for non-commercial purposes; commercial use requires prominent attribution and a notice below US$20M yearly revenue or prior authorization above it; Appendix prohibits listed harmful uses; https://huggingface.co/MiniMaxAI/MiniMax-M3/blob/main/LICENSE'])
        if lname=='modified-mit':
            return cls(True,'MiniMax-Modified-MIT',commercial='allowed',evidence=['MiniMax Modified MIT License: royalty-free permission to use, copy, modify, merge, publish, distribute, sublicense and sell with notice; https://github.com/MiniMax-AI/MiniMax-M2/blob/main/LICENSE'])
        if 'non-commercial' in lname or lname=='other' or lname=='':
            return cls(True,'MiniMax-Non-Commercial-License',commercial='prohibited',evidence=['MiniMax Non-Commercial License: MIT-style permission free of charge to deal in the Software for non-commercial purposes, including use, copy, modify, merge, publish, distribute and sublicense; commercial use requires prior written authorization; https://raw.githubusercontent.com/MiniMax-AI/MiniMax-M2.7/main/LICENSE'])
    # Moonshot / Kimi
    if org=='moonshot-ai':
        if lname in ('kimi-k3','kimi-k3.1-pro'):
            return cls(True,lname,commercial='restricted',market_gate='competing-use',evidence=['Kimi K3 License: free permission to use, copy, modify, merge, publish, distribute, sublicense and sell; §2 separate agreement for MaaS businesses above US$20M 12-month revenue; §3 UI attribution above 100M MAU or US$20M monthly revenue; https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE'])
        return cls(True,'Kimi-K2.5-Modified-MIT',commercial='allowed',evidence=['Modified MIT License: free use, copy, modify, merge, publish, distribute, sublicense and sell with notice; UI attribution above 100M MAU or US$20M monthly revenue; https://huggingface.co/moonshotai/Kimi-K2.5/blob/main/LICENSE'])
    # Z.ai GLM
    if org=='zai':
        return cls(True,lname or 'glm-5.4',commercial='restricted',market_gate='competing-use',evidence=['GLM License: free permission to use, copy, modify, merge, publish, distribute, sublicense and sell; MaaS businesses above US$1B 12-month revenue (GLM-5.4) or US$10B (GLM-5.3) must pass a security review before commercial use; https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE'])
    # Baidu ERNIE
    if org=='baidu':
        return cls(True,'ERNIE-5.5-Flash-Base-Model-License-1.0',commercial='restricted',actor_gate='rule-description: Territory restriction and Acceptable Use Policy (Exhibit A)',evidence=['ERNIE 5.5 Flash Base Model License §2–§8: non-exclusive, royalty-free license to use, run, reproduce, modify, train, distribute and make derivatives; §4 commercial use free below US$50M related-product revenue with notice and requires written authorization above; §8 termination for breach preserves compliant recipients; §3.1 territory limit and Exhibit A AUP; https://huggingface.co/baidu/ERNIE-5.5-Flash-Base/blob/main/LICENSE'])
    # NACE AI Open RAIL-M
    if org=='nace-ai':
        if 'rail' in lname or lname=='':
            return cls(True,'NACE-AI-Open-RAIL-M-v1.1',commercial='restricted',share_alike='custom',reciprocity='other',actor_gate='rule-description: RAIL use restrictions carried to derivatives',market_gate='competing-use',evidence=['Nace.AI Open RAIL-M v1.1 §2–§6: worldwide, non-exclusive, royalty-free copyright/patent license to reproduce, prepare derivatives and distribute; research/personal free; commercial use below Attachment A thresholds free, paid hosted services require a commercial license; RAIL use restrictions must carry forward; https://huggingface.co/nace-ai/drex-v1.5/blob/main/LICENSE'])
        return cls(True,'NVIDIA-Open-Model-License',commercial='allowed',evidence=['NVIDIA Open Model License (base model card terms): free use, reproduction, distribution and modification; https://huggingface.co/nace-ai/kapitsa-super'])
    # Anthropic? none
    # NVIDIA OpenMDW
    if org=='nvidia' or lname=='openmdw-1.1':
        return cls(True,'OpenMDW-1.1',evidence=['OpenMDW-1.1 permits free-of-charge use, copy, modification and distribution, keeping the agreement and notices; https://openmdw.ai/license/1-1/'])
    # Ant Ling
    if org=='ant-ling':
        if lname=='mitnc-1.0':
            return cls(True,'MITNC-1.0',actor_gate='rule-description: No Capture (MITNC actor exclusion)',evidence=['MITNC-1.0 (MIT + No Capture): free use, copy, modification, distribution and sublicense; excludes listed capture actors; https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2/blob/main/LICENSE'])
        if lname=='groovascore-academic-research-license':
            return cls(True,'GroovaScore-Academic-Research-License',commercial='prohibited',evidence=['GroovaScore Academic Research License §2–§4: worldwide, non-exclusive, royalty-free license to use, reproduce, modify and distribute solely for non-commercial academic research; §3 forbids commercial and production use; https://huggingface.co/inclusionAI/GroovaScore/blob/main/LICENSE.txt'])
        if lname=='apache-2.0-and-cc-by-nc-4.0':
            return cls(True,'Apache-2.0-AND-CC-BY-NC-4.0',commercial='prohibited',evidence=['Card declares Apache-2.0 code plus CC-BY-NC-4.0 weights; non-commercial reuse permitted with attribution; https://github.com/inclusionAI/CodeWorldModel#acknowledgements-and-license'])
        if lname=='qwen-community-1.0':
            return cls(True,'Qwen-Community-1.0',commercial='allowed',evidence=['Qwen Community License 1.0: free use/copy/modify/distribute; attribution above 100M MAU or US$20M monthly revenue; https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE'])
        if lname=='minimax-h3-community-license':
            return cls(True,'MiniMax-H3-Community-License',commercial='restricted',actor_gate='rule-description: excluded territories EU, UK, Republic of Korea, USA; Acceptable Use Policy',evidence=['Inherits MiniMax H3 Community License Agreement §II–§III (non-exclusive royalty-free limited license; separate authorization above US$20M yearly revenue; Excluded Territories EU, UK, Republic of Korea, USA); https://huggingface.co/inclusionAI/Duo-1.0-causal-base/blob/main/LICENSE'])
        return None
    # Kyutai
    if org=='kyutai':
        if lname=='lfm1.0':
            return cls(True,'LFM-1.0',commercial='restricted',evidence=['LFM 1.0 §2–§5: perpetual, irrevocable, royalty-free license; commercial use limited above US$10M annual revenue; https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B/blob/main/LICENSE'])
        if lname=='snap-inc-non-commercial-license':
            return cls(True,'Snap-Inc-Non-Commercial-License',commercial='prohibited',evidence=['Snap Inc. Non-Commercial License: non-commercial research use only; redistribution must retain the license text; no fee; https://huggingface.co/kyutai/AURA-5B/blob/main/LICENSE'])
        return None
    # Ampixa
    if org=='ampixa-labs':
        if lname=='audio8-community-license-v1.0':
            return cls(True,'Audio8-Community-License-1.0',commercial='restricted',actor_gate='rule-description: responsible-use and no-impersonation conditions',evidence=['Inherits Audio8 Community License v1.0 §2.1 (perpetual royalty-free non-commercial use/reproduce/modify/redistribute) and §2.2 (commercial use below US$2M annual revenue); https://huggingface.co/Audio8/Audio8-TTS-Preview-0.1b/blob/main/LICENSE'])
        if 'non-commercial-research' in lname:
            return cls(True,'Ampixa-Non-Commercial-Research-Release',adaptation='restricted',commercial='prohibited',evidence=['Ampixa Non-Commercial Research Release Terms: available for non-commercial research and education only; redistribution permitted with notices; commercial use/hosting/products not licensed; https://huggingface.co/ampixa/deva-ocr-75m-research/blob/main/LICENSE'])
        if lname=='ratna-model-terms':
            return cls(True,'Ratna-Model-Terms',commercial='allowed',evidence=['Ratna Model Terms: use and build freely, including derivatives and distillation, provided proper attribution “Ratna (Ampixa Labs)” is kept; https://huggingface.co/ampixa/ratna-asr/blob/main/LICENSE-MODEL.md'])
        if lname=='internal' or lname=='':
            return cls(False,'internal')
        return None
    if org=='tencentarc':
        return cls(True,'GAE-Academic-Use-License',commercial='prohibited',evidence=['GAE license: MIT-style permission free of charge to use, copy, modify, merge, publish, distribute and sublicense for academic purposes only; commercial and production use prohibited; https://huggingface.co/TencentARC/GAE-D128-1B/blob/main/LICENSE.txt'])
    if org=='dataifyresearch':
        return cls(True,'MiniMax-H3-Community-License',commercial='restricted',actor_gate='rule-description: excluded territories EU, UK, Republic of Korea, USA; Acceptable Use Policy',evidence=['Inherits MiniMax H3 Community License Agreement (non-exclusive royalty-free limited license; separate authorization above US$20M yearly revenue; Excluded Territories EU, UK, Republic of Korea, USA); https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3'])
    # Ant Ling unknown? etc
    return None

def classify(m):
    lid=m['license']['id']; info=hf.get(m['id'],{})
    hf_repo=m['access'].get('hugging_face') or ''
    gated = bool(m['access'].get('gated')) or info.get('gated') in (True,'auto','manual')
    # get license_name from hf meta or card frontmatter
    lname = info.get('license_name') or card_lname(m) or ''
    src = f"https://huggingface.co/{hf_repo}" if hf_repo else m['license'].get('url','')
    if lid in STD:
        own, ev = STD[lid]
        c = cls(True, own,
                adaptation=('restricted' if lid=='cc-by-nc-nd-4.0' else 'allowed'),
                commercial=('prohibited' if 'nc' in lid else 'allowed'),
                share_alike=('strong' if lid in ('cc-by-sa-4.0','cc-by-nc-sa-4.0','gpl-3.0') else 'none'),
                reciprocity=('share-alike' if lid in ('cc-by-sa-4.0','cc-by-nc-sa-4.0','gpl-3.0') else 'none'),
                evidence=[ev + (f'; {src}' if src else '')])
    elif lid=='apple-amlr':
        c = cls(False,'Apple-Machine-Learning-Research-License',commercial='prohibited',evidence=['Apple Machine Learning Research License: grant is personal, non-exclusive, worldwide, non-transferable, royalty-free, revocable and limited to Research Purposes; explicitly revocable; https://huggingface.co/apple/FLiTo/blob/main/LICENSE'])
    elif lid=='other':
        c = custom(m, lname)
        if c is None:
            # fallback by org/lname specifics
            if m['organization']=='moonshot-ai': c=cls(True,'Kimi-Modified-MIT',evidence=['Kimi license: free use/copy/modify/distribute; see model card license; '+src])
            elif m['organization']=='mistral': c=cls(True,'Mistral-Modified-MIT',commercial='restricted',evidence=['Mistral Modified MIT LICENSE: free use/copy/modify/distribute; commercial restriction for >US$20M global consolidated monthly revenue; '+src])
            elif lname: c=cls(False,lname,adaptation='restricted',commercial='prohibited',evidence=[f"Licence '{lname}': no public licence text or reuse grant identified in the model card; "+src])
            else: c=cls(False,'unknown',adaptation='restricted',commercial='prohibited',evidence=['No licence found in the model card or record; no reuse grant published; '+src])
        else:
            if c.get('license_id')=='internal': c=cls(False,'internal',adaptation='restricted',commercial='prohibited',evidence=['Model card license_name: internal; no public reuse licence text or grant found; https://huggingface.co/ampixa/sanoOCR'])
            # attach source where useful
            if src and not any(src in e for e in c['evidence']): c['evidence'].append(src)
    elif lid=='unknown':
        c = cls(False,'unknown',adaptation='restricted',commercial='prohibited',evidence=['No licence found in the model card or record; no reuse grant published; '+src])
    else:
        c = cls(False,lid,evidence=['Unclassified licence id '+lid+'; '+src])
    # gating overrides commons true -> false, unless the only source is stale status and HF API says public
    # gated from HF API (auto/manual/true) or access.gated, plus status:gated when HF gated is not explicitly false
    st = any(t=='status:gated' for t in m.get('tags',[]))
    hf_g = info.get('gated')
    hard_gate = bool(m['access'].get('gated')) or hf_g in (True,'auto','manual') or (st and hf_g is not False)
    if hard_gate:
        c['commons_licensed'] = False
        c['evidence'] = c['evidence'] + [f"Source access is gated (HF gated={hf_g}; access.gated={m['access'].get('gated')}; status:gated={st}); registration-gated source fails the operational test: {src}"]
    # for Trelis voice-isolator / barge-in-detector with status:gated but HF gated false, record note
    if st and hf_g is False:
        c['evidence'] = c['evidence'] + [f"Catalogue tag status:gated is stale: HF API reports gated=false on 2026-12-30 and files are public ({src})"]
    out = {
      'model_id': m['id'],
      'name': m.get('name', m['id']),
      'organization': m.get('organization'),
      'license_name': lname or None,
      'source': src,
      **c,
    }
    return out

rows=[]
for f in glob.glob(DA+'/data/models/*.json'):
    m=json.load(open(f)); rows.append(classify(m))
rows.sort(key=lambda x:x['model_id'])
import collections
print('total',len(rows),'commons',sum(x['commons_licensed'] for x in rows),'fail',sum(not x['commons_licensed'] for x in rows))
print('by license',collections.Counter((x['license_id'],x['commons_licensed']) for x in rows).most_common(20))
print('unclassified examples')
for x in rows:
    if x['license_id']=='unknown' and x['commons_licensed'] is False:
        pass
print('FALSE non-gated:')
for x in rows:
    if not x['commons_licensed'] and 'Source access is gated' not in ' '.join(x['evidence']):
        print(x['model_id'],'|',x['organization'],'|',x['license_id'],'|',x['license_name'],'|',(x['evidence'][0][:90] if x['evidence'] else 'NO-EVIDENCE'))
json.dump({'schema_version':1,'generated':'2026-12-30','criteria':'commons-licensed operational test','models':rows},open(T+'/commons-audit.json','w'),indent=1)
