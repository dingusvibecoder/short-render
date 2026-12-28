import React from 'react';
import {Composition} from 'remotion';
import {BPhone} from './b-phone/Full';
export const Root: React.FC = () => <Composition id="BPhone" component={BPhone} width={1080} height={1920} fps={30} durationInFrames={1496} />;
