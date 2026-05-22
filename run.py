# run.py
import uuid
from graph.graph import build_graph

def run_research(query: str):
    graph  = build_graph()
    config = {"configurable": {"thread_id": str(uuid.uuid4())}}

    initial_state = {
        "query":         query,
        "messages":      [],
        "task_queue":    [],
        "findings":      {},
        "citations":     [],
        "synthesis":     "",
        "quality_score": 0.0,
        "gaps":          [],
        "iteration":     0,
        "status":        "running",
        "next_agent":    "",
    }

    print(f"\n🔬 Starting research: {query}")
    print("=" * 60)

    for step in graph.stream(initial_state, config):
        for node_name, output in step.items():
            print(f"\n▶ Node: [{node_name}]")
            if "next_agent" in output:
                print(f"  → next agent : {output['next_agent']}")
            if "iteration" in output:
                print(f"  → iteration  : {output['iteration']}")
            if "quality_score" in output:
                print(f"  → quality    : {output['quality_score']:.2f}")
            if "synthesis" in output and output["synthesis"]:
                print(f"  → synthesis  : {len(output['synthesis'])} chars")

    # Get final state
    final = graph.get_state(config)
    values = final.values

    print(f"\n{'=' * 60}")
    print(f"✅ Research Complete!")
    print(f"   Quality Score : {values.get('quality_score', 0):.2f}")
    print(f"   Iterations    : {values.get('iteration', 0)}")
    print(f"\n📄 FINAL REPORT:\n")
    print(values.get("synthesis", "No report generated."))

    if values.get("citations"):
        print(f"\n📚 CITATIONS:")
        for c in values["citations"][:5]:
            print(f"  • {c['title']} — {c['url']}")

if __name__ == "__main__":
    queries = [
        "What are the latest breakthroughs in quantum computing in 2024?",
        "Impact of AI on healthcare in 2024",
        "Latest developments in electric vehicles",
        "How does CRISPR gene editing work?",
    ]

    for query in queries:
        run_research(query)
        print("\n" + "🔷" * 30 + "\n")
