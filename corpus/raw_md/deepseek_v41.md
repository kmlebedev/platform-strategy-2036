Get App

![QR Code](/images/app-qrcode-en.png)Scan to get DeepSeek App

中文EN

[DeepSeek Web](https://chat.deepseek.com/)[DeepSeek Harness](/en/harness/)[API Platform](https://platform.deepseek.com/)[API Docs](https://api-docs.deepseek.com/)[Downloads](/en/download/)[Join Us](https://talent.deepseek.com/)

中文EN

NewsSeptember 10, 2026

# Introducing DeepSeek-V4.1-Flash: smarter, faster, more efficient.

[Read Paper](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

* Introducing the smallest model in our new architecture family, with native visual understanding.
* Designed for greater capability, faster inference, higher throughput, and scaling to larger models.

![DeepSeek-V4.1-Flash agentic benchmark comparison](/images/blog/deepseek-v4-1-flash/agentic-benchmark.png)

## Asymmetric architecture. More intelligence, less cost.

* 552B-parameter MoE.
* New Causal Encoder–Decoder architecture: just 8B active parameters for input, 16B for output.
* New pretraining methods + larger-scale RL post-training deliver benchmark results ahead of flagship models, including DeepSeek-V4-Pro.

![DeepSeek-V4.1-Flash benchmark results](/images/blog/deepseek-v4-1-flash/benchmark-en.png)

## Smaller KV cache. Bigger savings.

Compared with the previous generation, V4.1-Flash’s KV cache needs just:

* 1/4 the HBM
* 1/8 the SSD storage

Cache-hit charges often account for a large share of agent costs. Compressing the cache cuts those costs significantly.

![DeepSeek KV cache size across model generations](/images/blog/deepseek-v4-1-flash/kv-cache.png)

## V4.1-Flash is now live on the DeepSeek API with native multimodal support.

Set your model to deepseek-flash.

* V4-Flash & V4-Flash-Vision-Exp are retired. For compatibility, deepseek-v4-flash and deepseek-v4-flash-vision-exp temporarily route to V4.1-Flash.
* Tests by multiple parties put V4.1-Flash ahead of V4-Pro on performance, cost, speed & total runtime. We’re phasing out V4-Pro.
* Starting at 04:00 UTC on Sept 14, 2026, all deepseek-v4-pro requests will route to V4.1-Flash at V4.1-Flash rates. This will continue until V4.1-Pro launches.

Official partners WorkBuddy (including CodeBuddy) & OpenCode now fully support V4.1-Flash. Try it today!

## More efficient architecture. Lower API prices.

V4.1-Flash lets us serve more users at a lower cost. We’re passing the savings on to you.

* Peak/off-peak pricing continues to balance demand.
* Off-peak rates are 50% of peak rates. Schedule flexible workloads off-peak to save.
* New pricing takes effect at 04:00 UTC on Sept 10, 2026.

![DeepSeek-V4.1-Flash API pricing](/images/blog/deepseek-v4-1-flash/pricing-en.jpg)

## Supporting open source. Expanding deployment options.

We’ll work closely with the open-source community on V4.1-Flash inference support and explore more deployment options.

Planning a large-scale deployment with 2,000 GPUs + a storage cluster? Let’s talk.

* [DeepSeek-V4.1-Flash — Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
* [DeepSeek-V4.1-Flash Technical Report](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)

* [Asymmetric architecture. More intelligence, less cost.](#asymmetric-architecture-more-intelligence-less-cost)
* [Smaller KV cache. Bigger savings.](#smaller-kv-cache-bigger-savings)
* [V4.1-Flash is now live on the DeepSeek API with native multimodal support.](#v41-flash-is-now-live-on-the-deepseek-api-with-native-multimodal-support)
* [More efficient architecture. Lower API prices.](#more-efficient-architecture-lower-api-prices)
* [Supporting open source. Expanding deployment options.](#supporting-open-source-expanding-deployment-options)

## Related content

[### DeepSeek-V4 Preview: Entering the Era of Affordable Million-Token Context

DeepSeek-V4 Preview is officially live & open-sourced. Welcome to the era of cost-effective 1M context length.

Read more](/en/news/v4-preview/)[### DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models

DeepSeek-V3.2 and V3.2-Speciale launch with world-leading reasoning, thinking in tool-use, and gold-medal performance in IMO, CMO, ICPC & IOI 2025.

Read more](/en/news/deepseek-v3-2/)[### Introducing DeepSeek-V3.2-Exp

DeepSeek-V3.2-Exp debuts DeepSeek Sparse Attention (DSA) for faster, more efficient training & inference on long context, with API prices cut by 50%+.

Read more](/en/news/v3-2-exp/)

[浙ICP备2023025841号](https://beian.miit.gov.cn/)[浙B2-20250178](https://tsm.miit.gov.cn/dxxzsp/xkz/xkzgl/resource/qiyesearch.jsp?num=%E6%B5%99B2-20250178&type=xuke)[浙公网安备33010502011812号](https://beian.mps.gov.cn/#/query/webSearch?code=33010502011812)

![QR Code](/images/qr-wechat.png)Scan to follow DeepSeek on WeChat

Products

[Downloads](/en/download/)[DeepSeek Web](https://chat.deepseek.com/)[DeepSeek Harness](/en/harness/)[API Platform](https://platform.deepseek.com/)[API Docs](https://api-docs.deepseek.com/)[API Pricing](https://api-docs.deepseek.com/quick_start/pricing)[Service Status](https://status.deepseek.com/)

Research

[DeepSeek V4.1](/en/news/deepseek-v4-1-flash/)[DeepSeek V4](/en/news/v4-preview/)[DeepSeek V3.2](/en/news/deepseek-v3-2/)[DeepSeek V3.1](/en/news/deepseek-v3-1/)[DeepSeek R1](/en/news/r1-0528/)[DeepSeek V3](/en/news/deepseek-v3/)[More](/en/news/)

Legal & Security

Report Security Issue[Transparency](/en/transparency/)

Join Us

[Careers](https://talent.deepseek.com/)

© 2026 DeepSeek. All rights reserved.

中文EN