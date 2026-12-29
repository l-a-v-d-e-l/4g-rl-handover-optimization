# Colab: surrogate ön eğitimi

`5g_handover_colab.ipynb` depoyu klonlar, ardından üç adım çalıştırır:

1. `scripts/benchmark.py --grid`: senaryoda adaptasyonun sabit ayara göre kazanç alanını ölçer.
2. `scripts/train_ppo.py --env surrogate`: PPO eğitir.
3. `scripts/benchmark.py --model ...`: modeli aynı seed'ler üzerinde 3GPP, hıza göre ölçeklenmiş TTT ve rastgele politikayla eşleştirilmiş olarak karşılaştırır.

Ayrı bir kod kopyası yoktur. Surrogate, srsRAN ortamıyla aynı kanal, RLF, ödül ve gözlem modüllerini kullanır (`handover/`). Eğitilen model doğrudan testbed'de değerlendirilebilir:

```bash
python3 scripts/benchmark.py --env srsran --episodes 15 --model models/runs/colab_sur/final.zip
```

Ya da testbed'de ince ayar yapılabilir:

```bash
python3 scripts/train_ppo.py --env srsran --steps 20000 --init-from models/runs/colab_sur/final.zip --run-name s2r
```

Surrogate'ın UE zamanlamaları (HO hazırlık süresi vb.) `scripts/analysis/calibrate_from_broker_events.py` ile testbed'den ölçülen değerlere göre ayarlanmalıdır.

Eski Phase 10 defteri ve script'leri `archive/legacy_colab/` altında duruyor. Eski 9 boyutlu gözlem kullandıkları için yeni modellerle uyumlu değiller.

**Not:** Depo kapalı (private). Colab'de `git clone` için GitHub'a erişim gerekir (ör. kişisel erişim token'ı Colab'in "Secrets" bölümünde tutulur; deftere ya da depoya yazılmaz).
