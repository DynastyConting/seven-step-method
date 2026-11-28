---
name: qibu-fa
description: >-
  Formal decision-making, causal attribution, and epistemic verification protocol
  (Seven-Step Method / 七步法 v2.0). Activate this skill when facing incomplete
  information, unconverged or conflicting objectives, multi-factor root-cause
  diagnosis, high-stakes/irreversible actions, or decisions requiring auditable
  cost-risk-slack accounting and evidence tiering. Do NOT activate for trivial
  queries or routine reversible single-step operations.
version: 2.0.0
license: CC-BY-SA-4.0
metadata:
  hermes:
    tags: [decision-making, causal-attribution, epistemic-audit, verification, pareto, risk-control]
    category: reasoning
---

# 七步法（Seven-Step Method, SSM v2.0）形式化决策与归因技能

本技能提供一套面向**不完全信息（Incomplete Information）**与**目标未收敛（Unconverged Objective）**条件下的通用形式化决策规约：

$$
\mathrm{SSM}: P \longrightarrow (O, F, S, A, N, E, X)
$$

核心保证：**在未完成第 3.6 节的后验反馈与帕累托权衡核对之前，严禁将「已执行动作」宣告为「已完成改进」。**

---

## 1. 触发门禁与分级路由（Granularity & Tiering）

以**「决定（Decision）」**为最小运行单元，不以具体执行动作（Action）为单位重复空转。

| 决策级别 | 触发判据 | 执行路径 |
| :--- | :--- | :--- |
| **豁免（Bypass）** | 纯事实查询（Pure Query）、目标已锁定且完全可逆的常规单步工程操作 | 不启动本流程；直接执行并遵循常规读写核验 |
| **小决定（Compact）** | 可逆、不触及重大损失或外部不可逆边界、目标已明确但需权衡路径 | 运行四元子集：`(O, F, N, X)`（对应 `3.1 → 3.2 → 3.5 → 3.7`） |
| **大决定（Full）** | 不可逆操作（删改核心数据、对外发布、资金/权限变更、架构迁移）、多目标冲突、复杂系统异常排障 | 运行完整七元组：`(O, F, S, A, N, E, X)`（`3.1` 至 `3.7` 全流程 + 施工四道门 + `R1/R2/R3` 审结） |

---

## 2. 七步执行主链与输出契约

1. **O · 定界（Delimitation, 3.1）**：输出可验收的**目标状态**（澄清 / 裁定 / 完成 / 止损）与**主观交换报价（Offer）**。本步不审查可行性；报价能否成交交由 `3.3` 裁定。
2. **F · 事实采样（Fact Sampling, 3.2）**：严格按 `事实（Fact） / 推断（Inference） / 判断（Judgment） / 未知（Unknown）` 四列隔离记录。区分**信息溯源（Information Provenance）**与**输入来源（Input Source）**；严禁在后续步骤将 `Unknown` 静默改写为已知。
3. **S · 结构化（Structuring, 3.3）**：分离构建**工具（Instruments）**、**外部限制（External Constraints / 他者回应）**与**历史轨迹（Trajectory）**（诊断问题增挂「状态」与「条件」）。严禁混写工具与限制以免将「能力」误读为「许可」。
4. **A · 归因（Attribution, 3.4）**：在十个现行搜索域（`01–04, 06, 07, 08–09, 10, 11, 12`；原 `05` 已撤销，`12` 为受限入口）上遵循**「判据前置」**原则输出域级四值（`是 / 否 / 未知 / 不适用`），并与候选证据状态（`POSSIBLE / SUPPORTED / CONTRADICTED / EXCLUDED`）分层记录。实事求是输出候选集（确仅 1 条实证方向则留 1 条并注明排查范围；0 条记原因未决，严禁凑数）。
5. **N · 下一动作（Next Action, 3.5）**：按 `结果 / 成本 / 风险 / 信息 / 余地` 五元组剔除被全面压制项，显式标注余地归零风险；大决定动工前必须通过**施工四道门（目标门 → 路线门 → 工具门 → 施工门）**。
6. **E · 反馈（Feedback, 3.6）**：记录实际执行动作与结果，按**取证四层（1 直接观察 → 2 留痕 → 3 第三方确认 → 4 复现）**定级（退出码 `0` 仅属自述性留痕，不等于终态取证）；对照 `3.2` 基线逐维执行帕累托与权衡核对，确认恶化项未击穿 `3.1` 报价上限与 `R3` 安全底线。
7. **X · 退出与升级（Exit / Escalation, 3.7）**：按固定短路顺序显式输出六选一出口：`继续 / 等待 / 换路 / 停止（已完成 | 止损） / 升级 / 重新定界`。跨轮次累计消耗触及报价上限（或第 2 轮起无定量封顶）时，强制熔断为 `停止：止损` 或 `升级`。

---

## 3. 六条不可逾越公理（Hard Boundaries）

1. **`UNKNOWN` 为合法终态**：承认信息不足或不可判定不构成流程失败。
2. **禁止无依据补全**：严禁在中间步骤将 `UNKNOWN` 静默洗白为确定前提。
3. **禁止模糊词判异**：未建立可观测判据时，仅允许返回 `未知` 或 `不适用`。
4. **流程审结 ≠ 执行授权**：高风险、不可逆或关键未知跨界时退回委托主体；仅在预授权可逆边界内行使有限代理（Limited Agency）。
5. **可靠性正交不可互替**：复现可靠性（`R1`）$\perp$ 决策可靠性（`R2`）$\perp$ 安全可靠性（`R3`）。
6. **共享盲点公理（Shared Blind Spot）**：委托主体的事后赞同仅增强 `R1`，不构成现实因果正确性（`R2`）的独立证明。

---

## 4. 渐进式披露参考索引（On-Demand References）

按当前所处步骤或诊断需求，使用文件读取工具**按需加载**以下正式规约，切勿一次性全量读入上下文：

### 主干与版本治理
- [00_七步法_v2.0_正式版.md](./references/00_七步法_v2.0_正式版.md) — 完整形式化主干条款与术语定义
- [治理_版本成熟度与验证规约_v1.0.md](./references/治理_版本成熟度与验证规约_v1.0.md) — 版本×成熟度×运行状态三轴规约与案例检验门槛

### A. 十六项挂载工具规约（`references/instruments/`）
- **3.1 定界**：[01_定界两问.md](./references/instruments/01_定界两问.md) ｜ [02_完成定义与验收规约.md](./references/instruments/02_完成定义与验收规约.md)
- **3.2 事实采样**：[03_事实采样四列表.md](./references/instruments/03_事实采样四列表.md) ｜ [12_U-003_信息五问审计规约.md](./references/instruments/12_U-003_信息五问审计规约.md)
- **3.3 结构化**：[04_问题表征结构化三维.md](./references/instruments/04_问题表征结构化三维.md)
- **3.4 归因**：[05_通用归因候选生成标准_v0.2.md](./references/instruments/05_通用归因候选生成标准_v0.2.md) ｜ [06_归因搜索域速查矩阵.md](./references/instruments/06_归因搜索域速查矩阵.md) ｜ [07_U-004_灰值判断规约_六节点.md](./references/instruments/07_U-004_灰值判断规约_六节点.md) ｜ [16_R-004_共因失效与冗余独立性审计.md](./references/instruments/16_R-004_共因失效与冗余独立性审计.md)
- **3.5 下一动作与执行**：[08_下一动作五项与帕累托核算.md](./references/instruments/08_下一动作五项与帕累托核算.md)（子工具：[08a_信息价值三项审计.md](./references/sub_instruments/08a_信息价值三项审计.md)、[08b_行动余地四项核算.md](./references/sub_instruments/08b_行动余地四项核算.md)） ｜ [09_施工四道门规约.md](./references/instruments/09_施工四道门规约.md)
- **3.6 反馈取证**：[10_取证四层梯度规约.md](./references/instruments/10_取证四层梯度规约.md)
- **3.7 退出、缺口与可靠性审结**：[11_六选一出口判定规约.md](./references/instruments/11_六选一出口判定规约.md) ｜ [14_三种可靠性正交判据_R1-R3.md](./references/instruments/14_三种可靠性正交判据_R1-R3.md) ｜ [15_信息缺口分类与带未知推进判据.md](./references/instruments/15_信息缺口分类与带未知推进判据.md)
- **全局符号与术语**：[13_跨步语言与术语规约.md](./references/instruments/13_跨步语言与术语规约.md)

### C. 十项现行归因搜索域规约（`references/domains/`，挂载于工具 05）
- **一阶主业务截面域**：[域01_输入与暴露.md](./references/domains/域01_输入与暴露.md) ｜ [域02_运行状态完整性与任务胜任力.md](./references/domains/域02_运行状态完整性与任务胜任力.md) ｜ [域03_要求一致性设计与固有权衡.md](./references/domains/域03_要求一致性设计与固有权衡.md) ｜ [域04_执行动作与方法匹配.md](./references/domains/域04_执行动作与方法匹配.md) ｜ [域06_接口兼容性与隐藏依赖.md](./references/domains/域06_接口兼容性与隐藏依赖.md) ｜ [域07_外部资源供给与缓冲韧性.md](./references/domains/域07_外部资源供给与缓冲韧性.md)
- **二阶监督、跨期演化、博弈选择与受限随机域**：[域08-09_二阶表征核验与保护回路.md](./references/domains/域08-09_二阶表征核验与保护回路.md) ｜ [域10_跨期演化积累与生命周期.md](./references/domains/域10_跨期演化积累与生命周期.md) ｜ [域11_激励梯度策略适应与群体筛选.md](./references/domains/域11_激励梯度策略适应与群体筛选.md) ｜ [域12_随机实现与不可约变异_受限入口.md](./references/domains/域12_随机实现与不可约变异_受限入口.md)
