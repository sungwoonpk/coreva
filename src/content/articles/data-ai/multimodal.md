> **Multimodal** models connect different kinds of data, such as images and text. A **contrastive** model learns one space where matching images and captions lie close, which allows classifying with text prompts. Other designs feed image features into a language model so it can talk about pictures.

A book listing has a photo and a title. A model that relates the two could check that they match, search photos with words or describe a cover.

## Three Designs

| Design | How | Example |
| --- | --- | --- |
| Joint embedding | Two encoders, trained so matching pairs are close | CLIP |
| Cross-attention | A language model attends to image features | Flamingo |
| Projection into tokens | Image features mapped to vectors the language model reads like words | LLaVA |

## CLIP

Radford and colleagues trained an image encoder and a text encoder on **400 million** image and text pairs with a contrastive loss: in a batch, each image should match its own caption and none of the others, as in [Self-Supervised and Contrastive Learning](/data-ai/self-supervised). To classify, write each class as a prompt such as "a photo of a dog" and pick the closest. No training on those classes is needed, called **zero-shot** classification.

## Adding Vision to a Language Model

Flamingo bridges a vision model and a language model with added cross-attention layers, and takes interleaved text and images, which lets it learn from a few examples in the prompt. LLaVA projects a vision encoder's outputs into the language model's input space with a learned matrix, then fine-tunes on image instructions generated with a text model.

## A Toy and Its Lesson

We made pictures of 4 shapes in 2 sizes, 8 combinations, and trained a joint embedding with captions made of a shape word and a size word. Two combinations were never shown:

| Tested On | Exact Caption of 8 | Shape Right | Size Right |
| --- | --- | --- | --- |
| Seen combinations | 98.5% | 99.4% | 99.0% |
| Held-out combinations | 14.0% | 50.2% | 36.7% |

On seen combinations it was nearly perfect. On unseen ones it did about as well as guessing, 12.5 percent for exact captions. Our model memorized pairs and did not learn that "big" and "plus" combine. CLIP's zero-shot ability comes from an enormous and varied training set, and doesn't follow from the design alone.

## Limits

- Counting, spatial relations and fine details are often weak
- **Hallucination**: describing objects that aren't there
- Biases from web captions carry over
- Images cost many tokens, so latency and cost rise
- Text inside an image can act as an instruction, a security risk, see [Guardrails](/system-design/guardrails)

## Evaluating

Test on your own images and questions, including trick cases such as a missing object. Compare with a text-only baseline to see how much the model actually uses the image.

## Key Points

- Joint embeddings relate images and text through a contrastive loss, and other designs feed image features to a language model
- CLIP classifies new classes by comparing images with written prompts
- Our small model scored 98.5 percent on seen combinations and 14 percent on held-out ones
- Zero-shot ability depends on large, varied training data
- <u>Test whether the model really uses the image</u>
