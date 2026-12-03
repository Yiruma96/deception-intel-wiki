# [事件] 连单刷单返利 / Task Scam（Boxer / Celadonsoft / U泉 / 万丽会 / Whale）

* **攻击类型**：金融欺诈（连单刷单返利）
* **活跃时间与地区**：2023–2026 · 中国大陆及全球
* **涉事软件与样本**：国内“U泉”、“万丽会”、“Whale”App；国际“Boxer”集群（`DeltaAirlineiVIP[.]com` 等，TRC-20 `TNuXZuENK3M4HBfE8YkLXGdx4EVNfJfx3J`，ERC-20 `0xD53529E83e12BE7677524210F9fb7E5fc6B3a425`）、仿冒 Celadonsoft / Picked Well（36 域）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 兼职/色诱引流与邀请码门控** | 社交私信、招聘广告或色诱评论区扫码侧载 App；注册页强制校验专属邀请码（拒绝任意码防分析），入账 10 USDT 体验金或展示伪造公司注册证书 | **【利益诱惑】**<br>「Receive a set of 40 apps data tasks; Profit of 0.5% per application; Activate with a 10 USDT.」<br>「0元加盟，网店创业」「日结300+、零门槛」 |
| **2. 小额返利正反馈与升 VIP** | 完成首轮小额点击/认证任务（如“车费认证、酒店认证、保密认证”），首笔 50–300 元提现秒到账，诱导充值升级 VIP 档位（$100–$50,000） | — |
| **3. 末段连单负余额锁死** | 进度卡在 `38/40` 节点必弹 4%“幸运大单/连单”，账户余额瞬间变负锁死全部本金；后端配置提现信用分门槛 `"creditWithdraw": "90"` | **【归咎差错 + 沉没成本绑架】**<br>「票数输入错误」「银行卡号输错」「信誉分不足」「系统风控」「操作失误需要连做三单才能解冻账号」「完成更多的订单才可提现」 |
| **4. 倒计时清零恐吓与线下收割** | 叠加分钟级倒计时威胁没收本金，部分国内案件转入“网约车送现金”绕开银行风控 | **【倒计时与损失恐吓】**<br>「8分钟内转账2万元否则弃单捐赠本金」「任务失败给商家、队友造成损失」「缴纳违约金、保证金」「现金通道解除风控」 |

### 汇聚信源与样本
* [Netcraft: Boxing Clever $1M Task Scam Cluster (2025-08-26)](https://www.netcraft.com/blog/boxing-clever-the-million-dollar-task-scam-cluster)
* [Netcraft: Recruitment Task Scam Apps (2025-05-06)](https://www.netcraft.com/blog/diving-into-the-talent-pool-threat-actors-target-job-seekers-with-complex-recruitment-scams)
* [Malwarebytes: Inside a Task Scam App (2025-03)](https://www.malwarebytes.com/blog/news/2025/03/i-spoke-to-a-task-scammer-heres-how-it-went)
* [澎湃新闻/西海公安：警惕约炮+刷单复合式诈骗 (2024-11-18)](https://www.thepaper.cn/newsDetail_forward_29386070)
* [凤凰网/中国消费者报：Whale App 0元加盟刷单骗局 (2024-06-26)](https://news.ifeng.com/c/8ajHZgtChKr)
* [中国警察网：刷单 App U泉案例](https://special.cpd.com.cn/2023/qmfz/yjjm/923/t_1104790.html)
