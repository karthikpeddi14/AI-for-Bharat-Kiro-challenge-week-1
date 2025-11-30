import streamlit as st
import os
import warnings
from dotenv import load_dotenv
import google.generativeai as genai
import json

warnings.filterwarnings('ignore')
load_dotenv()

# LLM use cases data
llm_use_cases = {
  "use_cases": {
    "text_generation / natural-language content creation": {
      "paid": {
        "model": "GPT-4 / GPT-4o (OpenAI)",
        "notes": "commonly used for high-quality text generation, long-form content, creative writing, professional copywriting",
        "latency": { "typical_first_token_ms": 16.5, "avg_response_latency_ms": "1000-2000" },
        "quality": "top-tier (used in benchmarks and strong for coherence, grammar, reasoning)"
      },
      "open_source": {
        "model": "Llama-based open-source LLMs (e.g. 13B-70B variants)",
        "notes": "free to self-host, sufficient for many text-generation tasks at lower cost",
        "latency": { "first_token_ms": "~100", "tokens_per_second": "~200-500 (on decent GPU)" },
        "quality": "medium-to-high (good for general content, though weaker than top proprietary)"
      }
    },
    "question answering / summarization / document understanding": {
      "paid": {
        "model": "Claude-type commercial LLMs",
        "notes": "good at summarization, Q&A, long-context reasoning, enterprise-style document processing",
        "latency": { "first_token_ms": "~17", "response_time_ms": "~1200" },
        "quality": "high (strong performance in comprehension and summarization benchmarks)"
      },
      "open_source": {
        "model": "MPT-7B / MPT / smaller open-source LLMs",
        "notes": "suitable for simpler summarization, Q&A, local document processing, cost-effective",
        "latency": { "first_token_ms": "~46-60 (on single GPU)", "token_speed": "~200-400 tokens/sec" },
        "quality": "medium (okay for internal tools, not for high-stakes outputs)"
      }
    },
    "code generation / programming assistance": {
      "paid": {
        "model": "GPT-4 / advanced LLM APIs",
        "notes": "used widely for code completion, code generation, refactoring, documentation, debugging assistance",
        "latency": { "first_token_ms": "~17", "response_time_ms": "depends on output length" },
        "quality": "among best for reliability, context understanding, complex code generation"
      },
      "open_source": {
        "model": "Open-source code-oriented LLMs (like Code-Llama or open-source variants fine-tuned for code)",
        "notes": "free/self-hostable, good for offline or private coding tools, prototypes, internal automation",
        "latency": { "first_token_ms": "~50-150 (depending on hardware)", "token_speed": "~200-500 tokens/sec" },
        "quality": "moderate — may need human verification, but often good for boilerplate or simple tasks"
      }
    },
    "semantic search / information retrieval / RAG (retrieval-augmented generation)": {
      "paid": {
        "model": "Enterprise LLM + vector store + API stack",
        "notes": "combines external documents + LLM reasoning to answer queries grounded in actual data",
        "latency": { "end_to_end_query_time_s": "1–3 (optimized)" },
        "quality": "good — factual, grounded answers if retrieval is correct"
      },
      "open_source": {
        "model": "Self-hosted open LLM (e.g. Llama-family) + open vector DB + open RAG stack",
        "notes": "zero license cost, fully controllable, good for private knowledge bases or internal corpora",
        "latency": { "retrieval_ms + generation_time": "~200-500 ms + generation (hardware dependent)" },
        "quality": "acceptable for internal tools; depends heavily on retrieval correctness"
      }
    },
    "text classification / sentiment analysis / document processing": {
      "paid": {
        "model": "API-based LLM classification endpoints",
        "notes": "used for sentiment analysis, customer feedback processing, spam detection, NER, document metadata extraction",
        "latency": { "classification_request_ms": "<200" },
        "quality": "good for general-purpose classification; may need fine-tuning for domain-specific accuracy"
      },
      "open_source": {
        "model": "Smaller open-source LLMs or fine-tuned classification models",
        "notes": "free/self-hostable, good for batch processing or internal data pipelines",
        "latency": { "per_request_ms": "50-200 on GPU (hardware dependent)" },
        "quality": "varies; may be lower than commercial unless fine-tuned carefully"
      }
    },
    "machine translation / multilingual tasks": {
      "paid": {
        "model": "Commercial multilingual LLMs (from major providers)",
        "notes": "used for document translation, localization, cross-language support, global communication",
        "latency": { "similar to text generation: ~500 ms to 2s depending on prompt/output size" },
        "quality": "typically high for major languages; may degrade for rare language pairs"
      },
      "open_source": {
        "model": "Open-source multilingual LLMs or open MT models",
        "notes": "free to run for multilingual translation, useful for research or non-commercial localization",
        "latency": { "hardware dependent; similar to generation tasks" },
        "quality": "lower than top commercial; may struggle with idioms, rare languages, domain-specific vocabulary"
      }
    },
    "multimodal / vision-language tasks (image + text)": {
      "paid": {
        "model": "Commercial multimodal LLM/VLM models from big providers",
        "notes": "used for image captioning, multimodal chat, document + image understanding, combined media tasks",
        "latency": { "image_processing + generation": "often 1–3 s depending on image size and complexity" },
        "quality": "high (state-of-the-art multimodal performance in commercial offerings)"
      },
      "open_source": {
        "model": "Open-source vision-language models (e.g. LLaVA, InstructBLIP, etc.)",
        "notes": "free to experiment, good for research, prototyping, private or offline multimodal tasks",
        "latency": { "slower than optimized commercial; maybe a few seconds per inference with GPU" },
        "quality": "medium — acceptable for non-critical tasks, but may lag behind commercial in robustness"
      }
    },
    "workflow automation / report generation / documentation drafting": {
      "paid": {
        "model": "Commercial LLMs via API + enterprise integrations",
        "notes": "automate report writing, meeting notes summarization, drafting emails or documents, generating SOPs",
        "latency": { "0.5–2 s per document chunk" },
        "quality": "good — sufficient for professional use when followed by human review"
      },
      "open_source": {
        "model": "Open-source LLMs self-hosted + integration scripts",
        "notes": "low cost; useful for internal automation, prototyping, custom pipelines",
        "latency": { "hardware dependent; variable" },
        "quality": "adequate for internal use; may need human editing for external quality"
      }
    }
  }
}

# Configure page
st.set_page_config(
    page_title="AI Model Recommender",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #667eea !important;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        padding: 0.75rem;
        border-radius: 10px;
        border: none;
    }
</style>
""", unsafe_allow_html=True)

class KPLLMRecommender:
    def __init__(self):
        try:
            api_key = os.getenv('GEMINI_API_KEY')
            if not api_key:
                raise ValueError("GEMINI_API_KEY not found in environment variables")
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-2.0-flash')
        except Exception as e:
            st.error(f"❌ Failed to initialize AI model: {str(e)}")
            st.info("💡 Please make sure your GEMINI_API_KEY is set in the .env file")
            raise
    
    def find_matching_usecases(self, user_query):
        """Find the best matching use cases from the JSON data"""
        available_usecases = list(llm_use_cases["use_cases"].keys())
        
        prompt = f"""Given this user query: "{user_query}"

Available use cases:
{json.dumps(available_usecases, indent=2)}

Find the single BEST matching use case from the available list that matches the user's query.
Return ONLY the exact use case key as a JSON string, nothing else.

Example format: "text_generation / natural-language content creation"
"""
        
        try:
            response = self.model.generate_content(prompt)
            result = response.text.strip()
            
            # Clean up response
            if "```json" in result:
                result = result.split("```json")[1].split("```")[0].strip()
            elif "```" in result:
                result = result.split("```")[1].split("```")[0].strip()
            
            # Remove quotes if present
            result = result.strip('"\'')
            
            # Validate it's in our use cases
            if result in available_usecases:
                return result
            else:
                # Try fuzzy matching
                for uc in available_usecases:
                    if result.lower() in uc.lower() or uc.lower() in result.lower():
                        return uc
                return None
        except Exception as e:
            st.error(f"❌ Something went wrong while analyzing your query: {str(e)}")
            st.info("💡 Try simplifying your query or check your internet connection")
            return None
    
    def narrate_recommendations(self, user_query, usecase_key, paid_info, free_info):
        prompt = f"""You are an AI expert helping someone find the best AI/ML models for their needs.

User Query: "{user_query}"

Matched Use Case: {usecase_key}

PAID MODEL INFORMATION:
{json.dumps(paid_info, indent=2)}

FREE/OPEN-SOURCE MODEL INFORMATION:
{json.dumps(free_info, indent=2)}

Please provide a friendly, conversational recommendation that:
1. Acknowledges what the user is looking for
2. Explains the PAID model option with details about:
   - The model name
   - Why it's good for this use case (from notes)
   - Performance characteristics (latency, quality)
3. Explains the FREE/OPEN-SOURCE model option with details about:
   - The model name
   - Why it's good for this use case (from notes)
   - Performance characteristics (latency, quality)
4. Compares the trade-offs between paid and free options
5. Keeps it concise, friendly, and easy to understand

Format your response in a natural, conversational way with clear sections for paid and free options."""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            st.error(f"❌ Failed to generate recommendations: {str(e)}")
            st.info("💡 The AI service might be temporarily unavailable. Please try again in a moment.")
            return None

# Initialize session state
if 'recommender' not in st.session_state:
    try:
        st.session_state.recommender = KPLLMRecommender()
    except Exception as e:
        st.error("❌ Failed to initialize the application. Please check your configuration.")
        st.stop()

# Header
st.markdown('<h1 class="main-header">🤖 AI Model Recommender</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Find the perfect AI model for your use case</p>', unsafe_allow_html=True)

# Input section
user_query = st.text_input(
    "What kind of AI model are you looking for?",
    placeholder="e.g., I want a model for images, I need a chatbot, text summarization tool...",
    key="query_input",
    on_change=lambda: st.session_state.update({"trigger_search": True})
)

search_button = st.button("🔍 Find Models", type="primary")

# Process query - trigger on button click OR enter key
if (search_button or st.session_state.get("trigger_search", False)) and user_query:
    # Reset trigger
    if "trigger_search" in st.session_state:
        st.session_state.trigger_search = False
    try:
        with st.spinner("🔍 Analyzing your query..."):
            usecase_key = st.session_state.recommender.find_matching_usecases(user_query)
        
        if usecase_key:
            st.success(f"✅ Matched use case: **{usecase_key}**")
            
            # Get model info from JSON
            usecase_data = llm_use_cases["use_cases"][usecase_key]
            paid_info = usecase_data["paid"]
            free_info = usecase_data["open_source"]
            
            with st.spinner("🤖 Generating personalized recommendations..."):
                narration = st.session_state.recommender.narrate_recommendations(
                    user_query, usecase_key, paid_info, free_info
                )
            
            if narration:
                st.markdown("---")
                st.markdown("## 💡 Your Personalized Recommendations")
                st.markdown(narration)
                
                # Show detailed info in expandable sections
                st.markdown("---")
                
                col_paid, col_free = st.columns(2)
                
                with col_paid:
                    with st.expander("💰 Paid Model Details"):
                        st.markdown(f"**Model:** {paid_info['model']}")
                        st.markdown(f"**Notes:** {paid_info['notes']}")
                        st.markdown(f"**Quality:** {paid_info['quality']}")
                        st.json(paid_info['latency'])
                
                with col_free:
                    with st.expander("🆓 Free/Open-Source Model Details"):
                        st.markdown(f"**Model:** {free_info['model']}")
                        st.markdown(f"**Notes:** {free_info['notes']}")
                        st.markdown(f"**Quality:** {free_info['quality']}")
                        st.json(free_info['latency'])
        else:
            st.warning("⚠️ Couldn't find a matching use case from your query. Please try rephrasing it.")
            st.info("💡 Try queries like: 'text generation', 'code generation', 'translation', 'image understanding', etc.")
    
    except Exception as e:
        st.error(f"❌ An unexpected error occurred: {str(e)}")
        st.info("💡 Please refresh the page and try again. If the problem persists, check your API key configuration.")

elif search_button:
    st.warning("⚠️ Please enter a query to search for models.")

# Footer
st.markdown("---")
st.markdown(
    '<p style="text-align: center; color: #666;">Powered by Gemini AI & DuckDuckGo Search</p>',
    unsafe_allow_html=True
)
