from pathlib import Path

path = Path('Template/htmls/RUser/Predict_Road_Accident_Status.html')
text = path.read_text(encoding='utf-8')

replacements = [
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Select State Name </div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Select State Name </div></td>
                                    <td><select name="State">
                                      <option value="">---Select State Name---</option>
                                      {% for state in states %}
                                      <option value="{{ state }}" {% if selected.State == state %}selected{% endif %}>{{ state }}</option>
                                      {% endfor %}
                                    </select></td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center"><strong><span class="style10">Area_Name </span></strong></div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center"><strong><span class="style10">Area_Name </span></strong></div></td>
                                    <td><select name="Area_Name">
                                      <option value="">---Select Area Name---</option>
                                      {% for area in areas %}
                                      <option value="{{ area }}" {% if selected.Area_Name == area %}selected{% endif %}>{{ area }}</option>
                                      {% endfor %}
                                    </select></td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Traffic_Rules_Viaolation</div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Traffic_Rules_Viaolation</div></td>
                                    <td><select name="Traffic_Rules_Viaolation">
                                      <option value="">---Select Traffic_Rules_Viaolation---</option>
                                      {% for violation in traffic_violations %}
                                      <option value="{{ violation }}" {% if selected.Traffic_Rules_Viaolation == violation %}selected{% endif %}>{{ violation }}</option>
                                      {% endfor %}
                                    </select></td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11"><span class="style2">Vechile_Load</span></div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11"><span class="style2">Vechile_Load</span></div></td>
                                    <td><select name="Vechile_Load">
                                        <option value="">---Select Vechile_Load---</option>
                                        {% for load in vehicle_loads %}
                                        <option value="{{ load }}" {% if selected.Vechile_Load == load %}selected{% endif %}>{{ load }}</option>
                                        {% endfor %}
                                      </select></td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Enter Total Travelled Time</div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Enter Total Travelled Time</div></td>
                                    <td><input type="text" name="Time" placeholder="Enter Time" value="{{ selected.Time|default:'' }}">
                                    <span class="style1">(Hours)</span></td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Road_Class</div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Road_Class</div></td>
                                    <td><select name="Road_Class">
                                      <option value="">---Select Road_Class</option>
                                      {% for road_class in road_classes %}
                                      <option value="{{ road_class }}" {% if selected.Road_Class == road_class %}selected{% endif %}>{{ road_class }}</option>
                                      {% endfor %}
                                    </select>                                    </td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Road_Surface</div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Road_Surface</div></td>
                                    <td><select name="Road_Surface">
                                      <option value="">---Select  Road_Surface ---</option>
                                      {% for surface in road_surfaces %}
                                      <option value="{{ surface }}" {% if selected.Road_Surface == surface %}selected{% endif %}>{{ surface }}</option>
                                      {% endfor %}
                                    </select></td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Lighting_Conditions</div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Lighting_Conditions</div></td>
                                    <td><select name="Lighting_Conditions">
                                      <option value="">---Select  Lighting_Conditions ---</option>
                                      {% for lighting in lighting_conditions %}
                                      <option value="{{ lighting }}" {% if selected.Lighting_Conditions == lighting %}selected{% endif %}>{{ lighting }}</option>
                                      {% endfor %}
                                    </select></td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Weather_Conditions</div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Weather_Conditions</div></td>
                                    <td><select name="Weather_Conditions">
                                      <option value="">---Select  Weather_Conditions ---</option>
                                      {% for weather in weather_conditions %}
                                      <option value="{{ weather }}" {% if selected.Weather_Conditions == weather %}selected{% endif %}>{{ weather }}</option>
                                      {% endfor %}
                                    </select></td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Person_Type</div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Person_Type</div></td>
                                    <td><select name="Person_Type">
                                      <option value="">---Select  Person_Type---</option>
                                      {% for person_type in person_types %}
                                      <option value="{{ person_type }}" {% if selected.Person_Type == person_type %}selected{% endif %}>{{ person_type }}</option>
                                      {% endfor %}
                                    </select></td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Sex</div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Sex</div></td>
                                    <td><select name="Sex">
                                      <option value="">---Select  Sex ---</option>
                                      {% for sex in sexes %}
                                      <option value="{{ sex }}" {% if selected.Sex == sex %}selected{% endif %}>{{ sex }}</option>
                                      {% endfor %}
                                    </select>                                    </td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Age</div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Age</div></td>
                                    <td><input type="text" name="Age" placeholder="Enter Age" value="{{ selected.Age|default:'' }}"></td>'''
    ),
    (
        '<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Select Type_of_Vehicle</div></td>',
        '''<td height="44" bgcolor="#FF0000"><div align="center" class="style11">Select Type_of_Vehicle</div></td>
                                    <td><select name="Type_of_Vehicle">
                                      <option value="">--- Select Type_of_Vehicle--</option>
                                      {% for vehicle_type in vehicle_types %}
                                      <option value="{{ vehicle_type }}" {% if selected.Type_of_Vehicle == vehicle_type %}selected{% endif %}>{{ vehicle_type }}</option>
                                      {% endfor %}
                                    </select>                                    </td>'''
    )
]

for old, new in replacements:
    idx = text.find(old)
    if idx == -1:
        raise SystemExit(f"Missing block: {old[:80]!r}")
    # remove old block between the marker and the next closing select or input end
    if 'select name' in new:
        end = text.find('</select></td>', idx)
        if end == -1:
            raise SystemExit('Missing closing select tag')
        end += len('</select></td>')
    else:
        end = text.find('</td>', idx)
        if end == -1:
            raise SystemExit('Missing closing td tag')
        end += len('</td>')
    text = text[:idx] + new + text[end:]

text = text.replace('------{{objs}} ------', "------{{ prediction|default:'No prediction yet' }} ------")
path.write_text(text, encoding='utf-8')
print('done')
