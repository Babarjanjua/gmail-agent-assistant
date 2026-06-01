from graph import graph


def main():
    png_data = graph.get_graph().draw_mermaid_png()

    with open("assets/workflow_diagram.png", "wb") as f:
        f.write(png_data)

    print("Workflow diagram saved to assets/workflow_diagram.png")


if __name__ == "__main__":
    main()