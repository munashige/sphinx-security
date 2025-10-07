from docutils import nodes
from docutils.parsers.rst import Directive
from sphinx.application import Sphinx
import hashlib

class PasswordNode(nodes.General, nodes.Element):
    pass

class PasswordDirective(Directive):
    has_content = True
    optional_arguments = 1

    def run(self):
        if self.arguments:
            password = self.arguments[0]
        else:
            if not hasattr(self.state.document.settings.env.config, 'admin_password'):
                raise self.error("admin_password not configured in conf.py")
            password = self.state.document.settings.env.config.admin_password

        node = PasswordNode()
        node['password'] = password
        self.state.nested_parse(self.content, self.content_offset, node)
        return [node]

def html_visit_password_node(self, node):
    content_hash = hashlib.md5(''.join(child.astext() for child in node.children).encode()).hexdigest()
    
    self.body.append(f'''
    <div class="password-protected">
        <div class="password-content" id="pw-content-{content_hash}" style="display:none;">
    ''')
    
    for child in node.children:
        child.walkabout(self)
    
    self.body.append(f'''
        </div>
        <div class="password-prompt" id="pw-prompt-{content_hash}" style="
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.5rem;
            cursor: pointer;
        ">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                <circle cx="12" cy="12" r="3"></circle>
            </svg>
#            define lock message here
            <span>Hidden content</span>
        </div>
    </div>

    <script>
    // Global unlock function
    function checkPassword(correctPassword) {{
        // Check global unlock state first
        if (localStorage.getItem('sphinx_global_unlock') === 'true') {{
            unlockAllContent();
            return true;
        }}
        
        const entered = prompt("Password required:");
        if (entered === correctPassword) {{
            localStorage.setItem('sphinx_global_unlock', 'true');
            unlockAllContent();
            return true;
        }} else if (entered !== null) {{
            alert("✗ Incorrect password");
        }}
        return false;
    }}
    
    function unlockAllContent() {{
        document.querySelectorAll('.password-content').forEach(el => {{
            el.style.display = 'block';
        }});
        document.querySelectorAll('.password-prompt').forEach(el => {{
            el.style.display = 'none';
        }});
    }}
    
    // Initialize on page load
    document.addEventListener('DOMContentLoaded', function() {{
        if (localStorage.getItem('sphinx_global_unlock') === 'true') {{
            unlockAllContent();
        }} else {{
            // Set up click handlers
            document.querySelectorAll('.password-prompt').forEach(el => {{
                el.addEventListener('click', function() {{
                    checkPassword('{node['password']}');
                }});
            }});
        }}
    }});
    </script>
    ''')
    
    raise nodes.SkipNode

def latex_visit_password_node(self, node):
    # Completely skip latex content without any trace
    raise nodes.SkipNode

def setup(app):
    app.add_node(PasswordNode,
                 html=(html_visit_password_node, None),
                 latex=(latex_visit_password_node, None))
    app.add_directive('password', PasswordDirective)
    app.add_config_value('admin_password', '', 'html')
    
    return {
        'version': '1.5',
        'parallel_read_safe': True,
        'parallel_write_safe': True,
    }
