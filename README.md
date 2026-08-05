# Yaoshi Unknown Unknowns

一个用于发现高价值决策盲区的 Agent Skill。它先检查问题是如何被分类和观察的，再把隐藏前提与替代方案改写为可证伪命题，用当前证据、反例和最低成本验证动作收敛候选空间。

它适合技术选型、商业判断、产品策略和个人决策，但不承诺找全所有未知，也不会替用户自动执行购买、部署、监控或最终决策。

## 核心方法

1. 界定决策对象、已知选项、约束和时间窗口。
2. 从分类、组合、层级、主体、时间和问题重构中选择至少三个相关镜头。
3. 将候选写成可被反例推翻的陈述。
4. 对可能变化的事实查证当前一手来源。
5. 按决策影响和证据状态保留 3 至 7 个高价值发现。

完整规则见 [`SKILL.md`](SKILL.md)。

## 安装

把仓库克隆到 Agent 能发现的 Skill 目录：

```bash
git clone https://github.com/yaoshi-labs/yaoshi-unknown-unknowns.git ~/.codex/skills/yaoshi-unknown-unknowns
```

也可以复制整个目录到其他兼容 Agent 的项目级 Skill 目录。入口文件必须保持为仓库根目录下的 `SKILL.md`。

## 使用

此 Skill 只允许显式调用：

```text
Use $yaoshi-unknown-unknowns 分析：我们只能选择完全自研或整套采购吗？
```

典型输出包括当前认知地图、主要盲区、未知候选卡、重构后的候选空间、建议动作和观察清单。涉及产品、价格、政策或市场变化时，运行环境需要提供联网查证能力。

### 输入

至少给出一个需要理解、选择或改变的事项。领域、已知选项、约束和时间窗口越清楚，扫描越容易收敛。缺少的信息只有在会改变扫描方向时才需要追问。

### 输出

每张未知候选卡区分内容性质、证据状态、决策影响、推翻条件和最低成本验证动作。证据状态只使用以下四个值：

- `已证实`
- `强信号`
- `合理假设`
- `待核查`

运行环境无法联网时，动态事实必须降级为 `待核查`，不能用模型记忆替代当前证据。

## 目录

```text
.
├── SKILL.md
├── agents/openai.yaml
├── evals/
│   ├── evals.json
│   └── trigger-evals.json
├── reports/model-eval-2026-08-05.md
├── reports/release-validation.md
├── reports/trigger-eval-2026-08-05.md
├── references/
│   ├── discovery-lenses.md
│   ├── epistemic-model.md
│   └── evidence-and-prioritization.md
├── scripts/validate.py
└── tests/test_validate.py
```

## 验证

```bash
python3 scripts/validate.py .
python3 -m unittest discover -s tests -v
```

验证器检查入口、元数据、引用文件、显式调用边界、四值证据状态和 eval JSON 结构。单元测试还检查缺失引用能被阻断。它们不能替代真实模型 eval、联网证据核验或人工判断。

## 边界

- 不用于回答无需扩展候选空间的简单稳定事实。
- 不把假设、转述或预测升级为事实。
- 不用数字概率伪装证据质量。
- 不自动调用其他显式触发的 Skill，也不执行外部动作。
- 输出用于改善决策信息，不替代法律、医疗、财务或其他专业意见。

只读公开查证属于核心证据流程；购买、写入外部系统、发消息、修改配置和持续监控不在本 Skill 的权限内。即使它们出现在同一请求中，也需要脱离本 Skill 另行明确授权。

## 方法来源

方法受二阶观察和波普尔式批判理性主义启发，仓库中的流程、示例和文字为本项目的独立表述。详见 [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)。本项目与 eval 中提到的任何第三方产品均无隶属、赞助或背书关系。

## License

[MIT](LICENSE)
